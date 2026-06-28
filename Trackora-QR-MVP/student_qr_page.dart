import 'dart:convert';
import 'dart:async';
import 'package:flutter/material.dart';
import 'package:qr_flutter/qr_flutter.dart';
import 'package:otp/otp.dart';

/// Module B: Trackora Parent App — Dynamic QR Code Widget
///
/// Generates a secure, time‑based QR code using RFC 6238 TOTP.
/// The QR code contains:
///   {"student_id": "<uuid>", "timestamp": <unix_ts>, "totp": "<6-digit>"}
///
/// The TOTP rotates every 30 seconds to prevent cloning/screenshots.
/// A countdown timer shows seconds remaining until the next rotation.
class StudentQRCodeWidget extends StatefulWidget {
  final String studentId = "550e8400-e29b-41d4-a716-446655440000";
  final String sharedSecret = "OR4W22JRN5XG2Y2O"; // Base32 encoded

  @override
  _StudentQRCodeWidgetState createState() => _StudentQRCodeWidgetState();
}

class _StudentQRCodeWidgetState extends State<StudentQRCodeWidget> {
  String qrDataString = "";
  Timer? rotationTimer;
  int secondsRemaining = 30;

  @override
  void initState() {
    super.initState();
    generateQRData();
    // Tick every second; refresh QR precisely when a new 30‑second window starts
    rotationTimer = Timer.periodic(Duration(seconds: 1), (timer) {
      setState(() {
        secondsRemaining = 30 - (DateTime.now().second % 30);
        if (secondsRemaining == 30) {
          generateQRData();
        }
      });
    });
  }

  /// Generate a new TOTP code and build the QR JSON payload.
  ///
  /// Uses the `otp` package which implements RFC 6238:
  ///   - HMAC-SHA1
  ///   - 30‑second time step
  ///   - 6‑digit output
  void generateQRData() {
    final int timestamp = DateTime.now().millisecondsSinceEpoch;
    final String code = OTP.generateTOTPCodeString(
      widget.sharedSecret,
      timestamp,
      length: 6,
      interval: 30,
      algorithm: Algorithm.SHA1,
    );

    final Map<String, dynamic> payload = {
      "student_id": widget.studentId,
      "timestamp": (timestamp / 1000).round(),
      "totp": code,
    };

    setState(() {
      qrDataString = jsonEncode(payload);
    });
  }

  @override
  void dispose() {
    rotationTimer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text(
          "Scan this code to board",
          style: TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.bold,
            color: Colors.blueGrey[800],
          ),
        ),
        SizedBox(height: 20),
        Center(
          child: QrImageView(
            data: qrDataString,
            version: QrVersions.auto,
            size: 250.0,
            gapless: false,
          ),
        ),
        SizedBox(height: 10),
        Text(
          "Rotates in: $secondsRemaining seconds",
          style: TextStyle(color: Colors.red),
        ),
      ],
    );
  }
}
