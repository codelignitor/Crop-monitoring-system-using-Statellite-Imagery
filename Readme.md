🌱 Crop Monitoring System

A comprehensive web application for monitoring crop health using satellite imagery and vegetation indices analysis. This system combines a Django REST API backend with a Streamlit frontend to provide powerful agricultural insights.

🌾 Core Functionality

    Satellite Image Processing: Upload and analyze multispectral GeoTIFF images

    Vegetation Indices Calculation:

        NDVI (Normalized Difference Vegetation Index) - Plant health assessment

        NDWI (Normalized Difference Water Index) - Water content measurement

        EVI (Enhanced Vegetation Index) - Enhanced vegetation analysis

    Automated Reporting: Generate comprehensive crop health reports

    Interactive Dashboard: Real-time visualization of agricultural data

Vegetation Indices Calculations

    NDVI: (NIR - Red) / (NIR + Red) - Vegetation health

    NDWI: (NIR - Green) / (NIR + Green) - Water content

    EVI: 2.5 * (NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1) - Enhanced vegetation

 User Interface

    Multi-page Application: Intuitive navigation with Streamlit

    Interactive Visualizations: Heatmaps, charts, and statistical analysis

    File Upload & Preview: Support for various image formats

    Responsive Design: Works on different screen sizes

    Real-time Processing: Live progress indicators and results

 Technical Features

    RESTful API: Django REST Framework backend

    Synthetic Data Generation: Demo mode for testing

    Image Validation: File type and size checks

    Session Management: Persistent user data across pages

    Error Handling: Comprehensive error messages and fallbacks

 Contribution

    We welcome contributions! Please follow these steps:

    Fork the repository

    Create a feature branch (git checkout -b feature/AmazingFeature)

    Commit your changes (git commit -m 'Add some AmazingFeature')

    Push to the branch (git push origin feature/AmazingFeature)

    Open a Pull Request

📄 License

    This project is licensed under the MIT License - see the LICENSE file for details.