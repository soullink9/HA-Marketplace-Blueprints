// Zigbee2MQTT external converter: Aqara Floor Lamp T1 (LB-L18D) with zones, effects and scenes.
//
// Zigbee2MQTT releases up to zigbee-herdsman-converters 26.140.0 only know this lamp as a plain color light.
// Zone colors, the lamp's own effects and its built-in scenes were added upstream on 2026-12-06. This file
// brings that support to an older Zigbee2MQTT until a release includes it. Delete it after updating Zigbee2MQTT.
//
// Install: put this file in the `external_converters` folder next to Zigbee2MQTT's configuration.yaml
// (create the folder if needed), then restart Zigbee2MQTT. Needs Zigbee2MQTT 2.0 or newer.
//
// Ported from zigbee-herdsman-converters (src/devices/lumi.ts, MIT License, Copyright Koen Kanters).
// The Mood Lamp blueprint uses `custom_scene`, `custom_effect`, `segment_colors` and `scene`.

const {Zcl} = require("zigbee-herdsman");
const exposes = require("zigbee-herdsman-converters/lib/exposes");
const lumi = require("zigbee-herdsman-converters/lib/lumi");
const m = require("zigbee-herdsman-converters/lib/modernExtend");

const e = exposes.presets;
const ea = exposes.access;
const ZONES = 18;
const manufacturerCode = lumi.manufacturerCode;
const commandOptions = {manufacturerCode, disableDefaultResponse: true};

// Effects of the Aqara lights, by what they look like (Aqara publishes no names). Ids 4 and 14 do not exist.
const EFFECTS = {
    breathing: 1,
    twinkle: 2,
    rainbow_fade: 3,
    color_fade: 5,
    segment_fade: 6,
    wave: 7,
    running_wave: 8,
    hard_switch: 9,
    marquee: 10,
    marquee_2: 11,
    marquee_fast: 12,
    marquee_reverse: 13,
    alternating_dim: 15,
    color_wipe: 16,
    comet: 17,
    comet_reverse: 18,
    fill: 19,
};

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// CBOR unsigned integer (major type 0) or array header (major type 4).
const cbor = (major, value) => {
    if (value < 24) return [(major << 5) | value];
    if (value < 0x100) return [(major << 5) | 24, value];
    if (value < 0x10000) return [(major << 5) | 25, value >> 8, value & 0xff];
    return [(major << 5) | 26, (value >>> 24) & 0xff, (value >>> 16) & 0xff, (value >>> 8) & 0xff, value & 0xff];
};

// sRGB (0-255) to CIE xy, as in the Aqara app.
const rgbToXY = (r, g, b) => {
    const lin = (v) => (v > 0.04045 ? ((v + 0.055) / 1.055) ** 2.4 : v / 12.92);
    const [R, G, B] = [lin(r / 255), lin(g / 255), lin(b / 255)];
    const X = R * 0.4124564 + G * 0.3575761 + B * 0.1804375;
    const Y = R * 0.2126729 + G * 0.7151522 + B * 0.072175;
    const Z = R * 0.0193339 + G * 0.119192 + B * 0.9503041;
    const sum = X + Y + Z;
    if (sum === 0) throw new Error("Black cannot be shown; leave the color out instead");
    return [X / sum, Y / sum];
};

// HSV (hue 0-360, saturation 0-100) to RGB 0-255.
const hsToRgb = (hue, saturation) => {
    const s = saturation / 100;
    const f = (n) => {
        const k = (n + hue / 60) % 6;
        return Math.round(255 * (1 - s * Math.max(0, Math.min(k, 4 - k, 1))));
    };
    return [f(5), f(3), f(1)];
};

// Accepts "#rrggbb", {r, g, b}, {hue, saturation} or {x, y}. Returns one CBOR color entry {9?: 1, 4: xy}.
const colorEntry = (color, withWidth) => {
    let xy;
    if (isObject(color) && "x" in color) {
        xy = [Number(color.x), Number(color.y)];
    } else {
        let rgb;
        if (typeof color === "string" && /^#?[0-9a-f]{6}$/i.test(color.trim())) {
            const hex = color.trim().replace("#", "");
            rgb = [0, 2, 4].map((i) => Number.parseInt(hex.slice(i, i + 2), 16));
        } else if (isObject(color) && "r" in color) {
            rgb = [color.r, color.g, color.b].map(Number);
        } else if (isObject(color) && "hue" in color) {
            rgb = hsToRgb(Number(color.hue), Number(color.saturation ?? 100));
        } else {
            throw new Error(`Invalid color: ${JSON.stringify(color)} (use #rrggbb)`);
        }
        xy = rgbToXY(...rgb);
    }
    const [x, y] = xy.map((v) => Math.round(v * 0xffff));
    return [withWidth ? 0xa2 : 0xa1, ...(withWidth ? [0x09, 0x01] : []), 0x04, 0x1a, x >> 8, x & 0xff, y >> 8, y & 0xff];
};

// A scene for command 0x0A: 01 00 + a CBOR map. It must fit in one unfragmented frame (~70 bytes).
const sceneBuffer = (header, colorsKey, colors, withWidth) => {
    if (!Array.isArray(colors) || colors.length < 1 || colors.length > 23) throw new Error("colors must be an array of 1-23 colors");
    const scene = Buffer.from([...header, colorsKey, 0x80 + colors.length, ...colors.flatMap((c) => colorEntry(c, withWidth))]);
    if (scene.length > 70) throw new Error(`Scene too large for one Zigbee frame (${scene.length} > 70 bytes): use fewer colors`);
    return scene;
};

const encode = {
    // `stretch` spreads the colors over the lamp, `gradient` blends them, `repeat` repeats them zone by zone.
    static: (mode, colors) => {
        if (!["repeat", "stretch", "gradient"].includes(mode)) throw new Error("mode must be repeat, stretch or gradient");
        const n = Array.isArray(colors) ? colors.length : 0;
        const repeat = mode === "repeat";
        const head = [0x01, 0x00, repeat ? 0xa4 : 0xa5, 0x00, 0x03, 0x01, repeat ? 1 : 2, ...(repeat ? [] : [0x0e, mode === "gradient" ? 0xf5 : 0xf4])];
        return sceneBuffer([...head, 0x0f, ...cbor(0, n)], 0x10, colors, repeat);
    },
    // An effect name or id, speed 1-100 and the colors it cycles through.
    effect: (effect, speed, colors) => {
        const id = typeof effect === "string" && effect in EFFECTS ? EFFECTS[effect] : Number(effect);
        if (!(id >= 1 && id <= 19) || id === 4 || id === 14) throw new Error(`effect must be one of: ${Object.keys(EFFECTS).join(", ")}`);
        const s = Number(speed ?? 50);
        if (!(s >= 1 && s <= 100)) throw new Error("speed must be 1-100");
        const n = Array.isArray(colors) ? colors.length : 0;
        return sceneBuffer([0x01, 0x00, 0xa5, 0x00, 0x01, 0x07, ...cbor(0, id), 0x08, ...cbor(0, s), 0x13, ...cbor(0, n)], 0x14, colors, false);
    },
    // Zone colors: 01 00 | CBOR {0: 3, 1: 4, 15: run count, 16: [runs]}. Runs go from the top zone down, each
    // {4: x16 << 16 | y16, 9: zone count}, or {9: zone count} for zones that are off.
    segments: (value) => {
        if (!Array.isArray(value) || value.length === 0) throw new Error("segment_colors must be a non-empty array");
        const zones = new Array(ZONES + 1).fill(undefined);
        for (const item of value) {
            const segment = Number(item?.segment);
            if (!Number.isInteger(segment) || segment < 1 || segment > ZONES) throw new Error(`Invalid segment: ${item?.segment}. Must be 1-${ZONES}`);
            const {r, g, b} = item.color ?? {};
            if ([r, g, b].some((v) => typeof v !== "number" || v < 0 || v > 255)) {
                throw new Error(`Invalid color for segment ${segment}. Expected {r, g, b} with values 0-255`);
            }
            if (r + g + b > 0) {
                const [x, y] = rgbToXY(r, g, b);
                zones[segment] = ((Math.round(x * 0xffff) << 16) | Math.round(y * 0xffff)) >>> 0;
            }
        }
        const runs = [];
        for (let zone = ZONES; zone >= 1; zone--) {
            const last = runs[runs.length - 1];
            if (last && last.xy === zones[zone]) last.count++;
            else runs.push({xy: zones[zone], count: 1});
        }
        const body = [0x01, 0x00, 0xa4, 0x00, 0x03, 0x01, 0x04, 0x0f, ...cbor(0, runs.length), 0x10, ...cbor(4, runs.length)];
        for (const run of runs) {
            if (run.xy === undefined) body.push(0xa1, 0x09, ...cbor(0, run.count));
            else body.push(0xa2, 0x04, ...cbor(0, run.xy), 0x09, ...cbor(0, run.count));
        }
        return Buffer.from(body);
    },
};

const parseArgs = (value, key) => {
    const input = typeof value === "string" ? JSON.parse(value) : value;
    const args = Array.isArray(input) ? {colors: input} : input;
    if (!isObject(args)) throw new Error(`${key} must be a JSON object`);
    return args;
};

// Recalling or sending a scene switches music sync off. A scene sent with 0x0A also resets the lamp to full
// brightness, so the previous brightness is set again.
const send = async (endpoint, meta, command, payload) => {
    if (meta.state?.music_sync === "ON") {
        await endpoint.write("manuSpecificLumiLight", {musicSync: 0}, {manufacturerCode});
    }
    await endpoint.command("manuSpecificLumiLight", command, payload, commandOptions);
    const brightness = Number(meta.state?.brightness);
    if (command === "setScene" && brightness >= 1) {
        await sleep(300);
        await endpoint.command(
            "genLevelCtrl",
            "moveToLevel",
            {level: Math.min(254, Math.round(brightness)), transtime: 0, optionsMask: 0, optionsOverride: 0},
            {disableDefaultResponse: true},
        );
    }
    return {music_sync: "OFF", state: "ON"};
};

const lampScenes = {
    isModernExtend: true,
    toZigbee: [
        {
            key: ["scene"],
            convertSet: async (entity, key, value, meta) => {
                const sceneId = Number(value);
                if (!Number.isInteger(sceneId) || sceneId < 0 || sceneId > 255) throw new Error("scene must be 0-255");
                return {state: {scene: sceneId, ...(await send(meta.device.getEndpoint(1), meta, "recallScene", {sceneId}))}};
            },
        },
        {
            key: ["custom_scene", "custom_effect"],
            convertSet: async (entity, key, value, meta) => {
                const args = parseArgs(value, key);
                const scene = key === "custom_scene" ? encode.static(args.mode ?? "stretch", args.colors) : encode.effect(args.effect, args.speed, args.colors);
                const state = await send(meta.device.getEndpoint(1), meta, "setScene", {scene});
                return {state: {[key]: typeof value === "string" ? value : JSON.stringify(value), ...state}};
            },
        },
        {
            key: ["segment_colors"],
            convertSet: async (entity, key, value) => {
                await entity.command("manuSpecificLumiLight", "setScene", {scene: encode.segments(value)}, commandOptions);
                return {state: {segment_colors: value}};
            },
        },
    ],
    exposes: [
        e.numeric("scene", ea.SET).withValueMin(0).withValueMax(47).withDescription("Start one of the lamp's built-in scenes"),
        e
            .text("custom_scene", ea.SET)
            .withDescription('Still colors as JSON, e.g. {"mode":"gradient","colors":["#ff6000","#7a00ff"]}. Modes: stretch, gradient, repeat; up to 8 colors'),
        e
            .text("custom_effect", ea.SET)
            .withDescription(`Effect as JSON, e.g. {"effect":"wave","speed":20,"colors":["#0040ff","#00d0c0"]}. Effects: ${Object.keys(EFFECTS).join(", ")}; speed 1-100; up to 8 colors`),
        e
            .list(
                "segment_colors",
                ea.SET,
                e
                    .composite("segment_color", "segment_color", ea.SET)
                    .withFeature(e.numeric("segment", ea.SET).withValueMin(1).withValueMax(ZONES).withDescription("Zone number (1 is the bottom)"))
                    .withFeature(
                        e
                            .composite("color", "color", ea.SET)
                            .withFeature(e.numeric("r", ea.SET).withValueMin(0).withValueMax(255))
                            .withFeature(e.numeric("g", ea.SET).withValueMin(0).withValueMax(255))
                            .withFeature(e.numeric("b", ea.SET).withValueMin(0).withValueMax(255)),
                    ),
            )
            .withDescription("Set zone colors; zones that are not listed are switched off")
            .withCategory("config"),
    ],
};

module.exports = {
    zigbeeModel: ["lumi.models.4447_6207"],
    model: "LB-L18D",
    vendor: "Aqara",
    description: "Floor lamp T1 (zones, effects and scenes)",
    whiteLabel: [{vendor: "Aqara", model: "LB-L18E"}],
    extend: [
        m.identify(),
        m.light({colorTemp: {range: [111, 500]}, color: {modes: ["xy"]}, effect: false}),
        m.deviceAddCustomCluster("manuSpecificLumiLight", {
            name: "manuSpecificLumiLight",
            ID: 0xfc0f,
            manufacturerCode,
            attributes: {
                musicSync: {name: "musicSync", ID: 0x0013, type: Zcl.DataType.BOOLEAN, write: true},
                musicSyncEffect: {name: "musicSyncEffect", ID: 0x0015, type: Zcl.DataType.ENUM8, write: true, max: 0xff},
                musicSyncSensitivity: {name: "musicSyncSensitivity", ID: 0x0016, type: Zcl.DataType.UINT8, write: true, max: 0xff},
            },
            commands: {
                recallScene: {name: "recallScene", ID: 0x00, parameters: [{name: "sceneId", type: Zcl.DataType.UINT8}]},
                setScene: {name: "setScene", ID: 0x0a, parameters: [{name: "scene", type: Zcl.DataType.LONG_OCTET_STR}]},
            },
            commandsResponse: {},
        }),
        lampScenes,
        m.binary({
            name: "music_sync",
            cluster: "manuSpecificLumiLight",
            attribute: "musicSync",
            valueOn: ["ON", 1],
            valueOff: ["OFF", 0],
            description: "Music sync using the built-in microphone",
            zigbeeCommandOptions: {manufacturerCode},
            reporting: false,
        }),
        m.enumLookup({
            name: "music_sync_effect",
            cluster: "manuSpecificLumiLight",
            attribute: "musicSyncEffect",
            lookup: {stretch: 1, pulse: 2, dash: 3, flash: 4},
            description: "Music sync effect",
            zigbeeCommandOptions: {manufacturerCode},
            reporting: false,
        }),
        lumi.lumiModernExtend.lumiOffOnDuration(),
        lumi.lumiModernExtend.lumiOnOffDuration(),
        lumi.lumiModernExtend.lumiZigbeeOTA(),
    ],
};
