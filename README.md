# Cucla Captions

Export timed narration from a JSON timeline to UTF-8 SubRip or WebVTT.
This standalone Python 3.9+ tool uses the cue format from Cục Lạ Studio.
It runs offline with the standard library. No voice service, media files or API keys are needed.

## Quick start

Run from this directory. On Windows, replace python3 with py.

    python3 captions.py example.json demo.srt
    python3 captions.py example.json demo.vtt --offset-ms 250
    python3 -m unittest -v

The first command produces a cue starting at 00:00:00,000 and ending at 00:00:02,350.
The second delays every cue by 250 milliseconds. Choose a new filename for each run.

## Input

Use a JSON array or an object with a cues array as in example.json.
Each cue needs numeric start and end times in seconds and plain text in text.
Extra fields such as scene are ignored. Times are rounded to milliseconds.
The exporter rejects overlapping, negative, empty or out-of-order intervals
and timestamps of 100 hours or more. Adjacent cues may share a boundary.
It does not transcribe audio or infer timestamps.

## Hướng dẫn tiếng Việt

Thay nội dung trong example.json bằng lời thoại và thời gian tính bằng giây.
Chọn đuôi .srt cho trình dựng video hoặc .vtt cho trình phát web.
Nếu phụ đề hiện sớm 250 mili giây, thêm --offset-ms 250.
Khi báo lỗi cue 2, kiểm tra câu thứ hai và thời điểm kết thúc câu trước.

## Contributing

For timing bugs, include a minimal synthetic timeline, Python version,
command and expected output. Remove personal data before sharing.
Run the tests and add a regression case for changes to timing or escaping.

## License

Apache-2.0. See LICENSE. This distribution includes only the subtitle tool,
its documentation, tests and example data.
