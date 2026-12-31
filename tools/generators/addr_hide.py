import re, sys, pathlib
reps = [
 ('<strong>Address:</strong><br>308 Wincliff Dr<br>Buda, TX 78610', '<strong>Based in:</strong><br>Buda, TX 78610'),
 ('📍 308 Wincliff Dr<br>Buda, TX 78610', '📍 Buda, TX 78610'),
 ('based at 308 Wincliff Dr in Buda, Texas.', 'based in Buda, Texas.'),
 ('<dt>Address</dt><dd>308 Wincliff Dr, Buda, TX 78610</dd>', '<dt>Based in</dt><dd>Buda, TX 78610 (we come to you)</dd>'),
 ('<li>308 Wincliff Dr</li>\n          <li>Buda, TX 78610</li>', '<li>Based in Buda, TX 78610</li>'),
 ('Our base is 308 Wincliff Dr, Buda, TX 78610. Call', 'We are based in Buda, TX 78610 and come to you. Call'),
 ('308 Wincliff Dr, Buda, TX 78610 — about 25 miles in every direction.', 'Buda, TX 78610 — we serve about 25 miles in every direction.'),
 ('"streetAddress": "308 Wincliff Dr", ', ''),
 ('"streetAddress":"308 Wincliff Dr",', ''),
 ('"latitude": "30.09939", "longitude": "-97.86756"', '"latitude": "30.0852", "longitude": "-97.8403"'),
 ('"latitude":"30.09939","longitude":"-97.86756"', '"latitude":"30.0852","longitude":"-97.8403"'),
]
for f in sys.argv[1:]:
    p = pathlib.Path(f); s = p.read_text(); o = s
    for a, b in reps:
        s = s.replace(a, b)
        s = s.replace(a.replace('"', '\\"'), b.replace('"', '\\"'))  # escaped inside python strings
    if s != o: p.write_text(s); print('updated', f)
