
gen_flatbuffer:
    flatc --rust -o firmware/src/generated data/*.fbs 
gen_rust_fs:
    uv run scripts/generate_rust_client_file_embeds.py
