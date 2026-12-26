
# 🚦 AI-Based Real-Time Traffic Violation Detection System

An AI-Powered Real-Time Traffic Violation Detection System developed using Python, CNN, and Computer Vision to identify potential One-Way traffic violations. The system uses Tesseract OCR to extract vehicle details and identify registered vehicles. Upon detecting a violation, it sends instant notifications and features individual digital wallets with automatic fine deduction and balance tracking.

## 🚀 Key Features

- Real-Time Vehicle Detection and Classification using CNN.
- Vehicle Orientation Classification (Car Front / Car Back).
- Number Plate Text Extraction using Tesseract OCR.
- Automatic Registered Vehicle Identification.
- Instant Traffic Violation Notifications using Pushbullet API.
- Individual Vehicle-Based Notification Accounts.
- Digital Wallet Management.
- Automatic Fine Deduction and Balance Tracking.
- Insufficient Wallet Balance Detection.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Deep Learning:** CNN
- **Framework:** TensorFlow & Keras
- **Computer Vision:** OpenCV
- **OCR:** Tesseract OCR
- **Numerical Processing:** NumPy
- **GUI:** Tkinter
- **Notification Service:** Pushbullet API
- **Data Storage:** JSON

## 💰 Digital Wallet & Fine Management

| Parameter | Amount |
|---|---:|
| Initial Wallet Balance | ₹5,000 |
| Fine Amount | ₹1,000 |
| Remaining Balance | ₹4,000 |

- Each registered vehicle has an individual wallet.
- Fine amounts are automatically deducted after successful notification.
- Wallet balances are stored and maintained using JSON.
- Further notifications are stopped when the balance is insufficient.

## 🔄 System Workflow

1. Capture or receive a live vehicle image.
2. Process the image using the trained CNN model.
3. Classify the vehicle as Front or Back.
4. Identify potential traffic violations.
5. Extract vehicle-related text using Tesseract OCR.
6. Match the extracted text with registered vehicles.
7. Send instant Pushbullet notifications.
8. Deduct the fine from the corresponding digital wallet.
9. Update and maintain the wallet balance.

## 🔮 Future Enhancements

- Web-Based Traffic Monitoring Dashboard.
- Database Integration for Vehicle Records.
- Violation History and Transaction Reports.
- Advanced Vehicle Tracking and Monitoring.

## 👨‍💻 Developer

**Tejas B N**

GitHub: [@TEJASBN2710](https://github.com/TEJASBN2710)

## ⭐ Support

If you find this project interesting, consider giving this repository a ⭐ on GitHub!
