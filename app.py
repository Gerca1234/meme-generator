from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont
import io
import base64
import os
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def index():
    meme = None
    if request.method == "POST":
        file = request.files["image"]
        top = request.form["top"]
        bottom = request.form["bottom"]
        image = Image.open(file).convert("RGB")
        draw = ImageDraw.Draw(image)
        width, height = image.size
        font = ImageFont.load_default(size=max(12, width // 15))
        draw.text(
            (width / 2, 10),
            top.upper(),
            font=font,
            fill="white",
            stroke_width=2,
            stroke_fill="black",
            anchor="mt"
        )
        draw.text(
            (width / 2, height - 10),
            bottom.upper(),
            font=font,
            fill="white",
            stroke_width=2,
            stroke_fill="black",
            anchor="mb"
        )
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        meme = base64.b64encode(buffer.getvalue()).decode()
    return render_template("index.html", meme=meme)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))