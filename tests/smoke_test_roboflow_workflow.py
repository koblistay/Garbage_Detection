from backend.app.services.detector import WasteDetector


def test_roboflow_prediction_output_is_parsed() -> None:
    detector = WasteDetector()
    predictions = detector._parse_predictions(  # noqa: SLF001
        [
            {
                "predictions": [
                    {
                        "class": "dump_site",
                        "confidence": 0.9,
                        "x": 100,
                        "y": 120,
                        "width": 80,
                        "height": 60,
                    }
                ]
            }
        ]
    )

    assert predictions
    assert predictions[0].detected_class == "dump_site"
    assert predictions[0].confidence == 0.9
    assert predictions[0].bbox == (60.0, 90.0, 140.0, 150.0)
