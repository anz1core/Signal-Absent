init -2 python:
    renpy.register_shader(
        "signal.breath_vision",
        glsl=100,

        variables="""
            uniform sampler2D tex0;
            uniform float u_panic;
            uniform float u_mistake;
            varying vec2 v_tex_coord;
        """,

        fragment_300="""
            vec2 uv = v_tex_coord;
            vec2 center = vec2(0.5, 0.43);

            vec2 shift = (uv - center) * 0.012 * u_panic;       //Эффект хроматической аберрации
            gl_FragColor.r = texture2D(tex0, uv + shift).r;
            gl_FragColor.b = texture2D(tex0, uv - shift).b;

            float radius = length((uv - center) * vec2(1.32, 1.0));     //Затемнение краев и области под текстом
            float edge = smoothstep(0.19, 0.62, radius);
            float vignette = edge * mix(0.46, 0.97, u_panic);
            float bottom = smoothstep(0.51, 0.97, uv.y) * 0.96;
            vec3 shadow = vec3(0.027, 0.019, 0.025);
            gl_FragColor.rgb = mix(gl_FragColor.rgb, shadow, max(vignette, bottom)); 

            gl_FragColor.r += edge * 0.29 * u_mistake;      //Красные края при ошибке
        """,
    )
