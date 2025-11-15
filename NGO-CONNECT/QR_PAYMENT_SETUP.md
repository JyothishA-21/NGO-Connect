# QR Payment Setup Guide

Your NGO-CONNECT application already has QR code payment functionality built-in! Here's how to configure it:

## 🚀 Quick Setup

### Method 1: Using Environment Variables (Recommended)

1. **Edit the `.env` file** in your project root:
   ```env
   # Replace with your actual UPI details
   DONATIONS_UPI_ID=your-upi-id@bankname
   DONATIONS_UPI_NAME=Your NGO Name
   
   # Example:
   # DONATIONS_UPI_ID=ngoconnect@paytm
   # DONATIONS_UPI_NAME=NGO Connect Foundation
   ```

2. **Get your UPI ID** from your bank/payment app:
   - **PhonePe**: yourphone@ybl
   - **Google Pay**: yourphone@okicici
   - **Paytm**: yourphone@paytm
   - **BHIM**: yourphone@upi

### Method 2: Direct Code Modification

If you prefer to hardcode the values, edit `project/app.py` around line 908-909:

```python
upi_id = os.environ.get('DONATIONS_UPI_ID', 'your-actual-upi@bankname')
upi_name = os.environ.get('DONATIONS_UPI_NAME', 'Your Actual NGO Name')
```

## 🎯 How It Works

1. **Donor visits** `/donations/checkout`
2. **QR code generates automatically** with your UPI details
3. **Dynamic updates** when amount/message changes
4. **Multiple QR providers** ensure reliability
5. **Payment confirmation** system tracks donations

## 🔧 Features Already Built

- ✅ Dynamic QR code generation
- ✅ UPI payment integration  
- ✅ Amount selection tiles
- ✅ Custom amount input
- ✅ Anonymous donation option
- ✅ Payment reference tracking
- ✅ Donation confirmation system
- ✅ Admin donation management

## 🧪 Testing

1. Start your Flask app: `python app.py`
2. Login as a donor
3. Visit the donor dashboard
4. Click "Make Donation" or go to `/donations/checkout`
5. The QR code should display with your configured UPI details

## 🔒 Security Notes

- Never commit your actual UPI details to version control
- Use environment variables for production
- The `.env` file is gitignored by default

## 📱 Supported UPI Apps

The generated QR codes work with all major UPI apps:
- PhonePe, Google Pay, Paytm
- BHIM, Amazon Pay, WhatsApp Pay
- All bank UPI apps

Your QR payment system is ready to use! Just configure your UPI details and test it out.
