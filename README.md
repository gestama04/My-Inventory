# 📦 My Inventory

> Smart inventory management application built with **React Native**, **Expo** and **TypeScript**, featuring AI-powered product recognition, cloud synchronization, QR code sharing and inventory export.

<p align="center">
  <img src="assets/images/logo.png" alt="My Inventory Logo" width="140"/>
</p>

---

## 📱 Overview

My Inventory is a mobile application developed as the **Final Degree Project** for the Bachelor's Degree in **Computer Engineering and Telecommunications**.

The application was designed to simplify personal inventory management by allowing users to organise products, monitor stock, store product information, and use **Artificial Intelligence** to automatically recognise products from images.

Besides inventory management, the application also supports cloud synchronization, QR code sharing, inventory statistics, dark/light themes and exporting data in multiple formats.

> **Project Status:** Archived  
> Development has ended after the completion of the degree project. Some cloud services are no longer configured, so certain online features may require additional setup before running the application.

---

# ✨ Features

## 📦 Inventory Management

- Add, edit and delete products
- Product name and description
- Categories
- Quantity management
- Product images
- Product details
- Search inventory
- Stock monitoring
- Low stock detection
- Out of stock products

---

## 🤖 Artificial Intelligence

The application integrates **Google Gemini AI** to simplify inventory creation.

Users can simply photograph a product and the AI automatically identifies:

- Product name
- Suggested category

The generated information can then be reviewed before saving.

---

## ☁️ Cloud Integration

- Firebase Authentication
- Cloud Firestore database
- Cloudinary image storage
- User profiles
- Secure authentication

---

## 📊 Statistics

The application provides useful inventory insights, including:

- Products by category
- Inventory overview
- Low stock items
- Out of stock items

---

## 📤 Export

The complete inventory can be exported as:

- PDF
- Excel (.xlsx)
- JSON

Previously exported JSON files can also be imported back into the application.

---

## 📷 QR Code Sharing

Each product automatically generates its own QR Code.

Using the built-in scanner, another device running My Inventory can instantly import that product by simply scanning its QR Code.

---

## 🎨 User Experience

- Light Theme
- Dark Theme
- Responsive interface
- Modern Material Design inspired UI

---

# 🛠️ Tech Stack

## Mobile

- React Native
- Expo
- TypeScript
- Expo Router

## Backend & Cloud

- Firebase Authentication
- Cloud Firestore
- Cloud Functions

## AI

- Google Gemini API

## Storage

- Cloudinary

## Other Libraries

- Expo Image Picker
- Expo FileSystem
- Expo Camera
- Expo Notifications
- React Native SVG
- AsyncStorage

---

# 📁 Project Structure

```
app/
components/
services/
hooks/
assets/
functions/
```

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/gestama04/My-Inventory.git
```

Install dependencies:

```bash
npm install
```

If necessary:

```bash
npm install --legacy-peer-deps
```

Start Expo:

```bash
npx expo start
```

Run on Android:

```bash
npm run android
```

Run on iOS:

```bash
npm run ios
```

Run on Web:

```bash
npm run web
```

---

# 🔐 Environment Variables

Create a `.env` file in the project root.

Example:

```env
EXPO_PUBLIC_FIREBASE_API_KEY=your_api_key
EXPO_PUBLIC_FIREBASE_AUTH_DOMAIN=your_auth_domain
EXPO_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
EXPO_PUBLIC_FIREBASE_STORAGE_BUCKET=your_storage_bucket
EXPO_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
EXPO_PUBLIC_FIREBASE_APP_ID=your_app_id

EXPO_PUBLIC_GEMINI_API_KEY=your_gemini_api_key

EXPO_PUBLIC_CLOUDINARY_CLOUD_NAME=your_cloud_name
EXPO_PUBLIC_CLOUDINARY_UPLOAD_PRESET=your_upload_preset
```

Never commit API keys or private credentials.

---

# 📸 Screenshots

Screenshots will be added soon.

Suggested screenshots:

- Welcome Screen
- Login
- Inventory
- Add Product
- AI Recognition
- Statistics
- QR Scanner
- Profile
- Settings

---

# 📚 Academic Project

This application was developed as the **Final Degree Project** for the Bachelor's Degree in **Computer Engineering and Telecommunications**.

The project focused on combining modern mobile development with cloud technologies and Artificial Intelligence to create an intelligent inventory management solution.

Main areas explored include:

- Mobile Development
- Cloud Computing
- Artificial Intelligence
- QR Code Integration
- Data Export
- Firebase Services

---

# ⚠️ Current Status

This repository is preserved for portfolio purposes.

Although the source code is complete, some cloud services used during development are no longer configured, meaning that authentication, cloud synchronization and AI-related features may require additional setup before the application becomes fully operational.

---

# 📄 License

This project is available for portfolio and educational purposes.

---

# 👨‍💻 Author

**Bernardo Silva**

Bachelor's Degree in Computer Engineering and Telecommunications

GitHub: https://github.com/gestama04
LinkedIn: https://www.linkedin.com/in/eng-bernardo-silva
