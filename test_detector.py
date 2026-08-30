from detector import detect_sonar


image_path = "sample_images/sonar_test.jpg"

output_path = "sample_images/detected_sonar.jpg"


detections = detect_sonar(
    image_path,
    output_path
)


print()
print("🌊 AquaGuard AI")
print("------------------------")

if len(detections) == 0:

    print("No confident object detected.")

else:

    for detection in detections:

        print()
        print("🔎 DETECTION FOUND")
        print(
            "Object:",
            detection["class"]
        )

        print(
            "Confidence:",
            f"{detection['confidence'] * 100:.2f}%"
        )

        print(
            "Bounding Box:",
            detection["box"]
        )

print()
print(
    "Annotated image saved to:",
    output_path
)