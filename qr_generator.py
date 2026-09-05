"""
QR Code Generator
------------------
Generates a QR code image from text, a URL, or any string input.
Also supports generating a QR code for structured internship details.

Install dependencies first:
    pip install qrcode[pil]

Usage:
    python qr_generator.py
    (then follow the prompts)

Or import and use generate_qr() / generate_internship_qr() directly in your own code.
"""

import qrcode
from urllib.parse import urlencode


def generate_qr(data: str, filename: str = "qrcode.png", box_size: int = 10,
                 border: int = 4, fill_color: str = "black",
                 back_color: str = "white") -> str:
    """
    Generate a QR code image and save it to disk.

    Args:
        data: The text, URL, or data to encode.
        filename: Output image filename (e.g. 'output.png').
        box_size: Size of each box in pixels.
        border: Thickness of the border (minimum is 4).
        fill_color: Color of the QR code pattern.
        back_color: Background color.

    Returns:
        The path of the saved image.
    """
    qr = qrcode.QRCode(
        version=1,  # controls size (1 = smallest, auto-fits if data is bigger)
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)
    return filename


def generate_internship_qr(details: dict, filename: str = "internship_qr.png",
                            base_url: str = "https://yourusername.github.io/internship/viewer.html") -> str:
    """
    Build a URL with internship details as query parameters, and encode that
    URL into a QR code. When scanned, it opens base_url and displays the
    details on a formatted webpage (see viewer.html).

    Args:
        details: Dictionary of internship info, e.g.:
            {
                "Name": "Aditya Sharma",
                "Company": "Tech Solutions Pvt Ltd",
                "Role": "Software Development Intern",
                "Start Date": "01-06-2026",
                "End Date": "31-08-2026",
                "Supervisor": "Mr. Rakesh Kumar",
                "Stipend": "Rs. 10,000/month",
                "Location": "Bhopal, MP"
            }
        filename: Output image filename.
        base_url: The hosted URL of viewer.html (must be a real, publicly
            hosted link — see hosting instructions in the README/chat).

    Returns:
        The path of the saved image.
    """
    query_string = urlencode(details)
    full_url = f"{base_url}?{query_string}"
    print(f"\nEncoded URL: {full_url}")
    return generate_qr(full_url, filename)


def main():
    print("=== QR Code Generator ===")
    print("1. Simple text/URL QR code")
    print("2. Internship details QR code")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "2":
        print("\nEnter internship details (leave blank to skip a field):\n")
        fields = [
            "Name",
            "Company",
            "Role",
            "Start Date",
            "End Date",
            "Supervisor",
            "Stipend",
            "Location",
        ]
        details = {}
        for field in fields:
            value = input(f"{field}: ").strip()
            if value:
                details[field] = value

        # Allow adding any extra custom fields
        while True:
            extra = input("Add another custom field? (name=value, or press Enter to skip): ").strip()
            if not extra:
                break
            if "=" in extra:
                key, value = extra.split("=", 1)
                details[key.strip()] = value.strip()
            else:
                print("Please use the format: FieldName=Value")

        if not details:
            print("No details entered. Exiting.")
            return

        base_url = input(
            "\nEnter your hosted viewer.html URL "
            "(e.g. https://yourusername.github.io/internship/viewer.html): "
        ).strip()
        if not base_url:
            print("No hosting URL provided — cannot generate a working QR link. Exiting.")
            return

        filename = input("Enter output filename (default: internship_qr.png): ").strip()
        if not filename:
            filename = "internship_qr.png"
        if not filename.lower().endswith(".png"):
            filename += ".png"

        saved_path = generate_internship_qr(details, filename, base_url)
        print(f"\nQR code generated successfully: {saved_path}")
        print("\nEncoded details:")
        for k, v in details.items():
            print(f"  {k}: {v}")

    else:
        data = input("Enter the text or URL to encode: ").strip()
        if not data:
            print("No input provided. Exiting.")
            return

        filename = input("Enter output filename (default: qrcode.png): ").strip()
        if not filename:
            filename = "qrcode.png"
        if not filename.lower().endswith(".png"):
            filename += ".png"

        saved_path = generate_qr(data, filename)
        print(f"\nQR code generated successfully: {saved_path}")


if __name__ == "__main__":
    main()
