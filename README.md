# **Lyrics and Audio Generator**
This project uses Mira Flows to generate the lyrics of a random song and then create an audio file for that song.

---
## **Features**
- Takes The emotion and name of the singer as input
- Use custom flows to manage metadata and provide the lyrics
- Uses gTTS to convert lyrics to audio

---
## **Prerequisites**
1. **Mira Account**: Ensure you have created an account at [Mira Marketplace](https://console.mira.network/).
2. **API Key**: Generate an API Key from your [Mira Account Dashboard](https://console.mira.network/account/api-keys).
3. **Python**: Ensure you have Python 3.10.0 installed. Currently, `mira-sdk@0.1.8` is compatible with Python 3.10.0.
4. **Dependencies**: Install the required libraries using the steps in the **Setup** section.
---
## **Setup**
### 1. Clone the Repository
```bash
git clone 
cd building-your-own-flows
```
### 2. Install Dependencies
```bash
pip install mira-sdk python-dotenv
```
### 3. Configure the API Key
- Create a `.env` file in the root of the project:
  ```bash
  touch .env
  ```
- Add your Mira Marketplace API key to the `.env` file:
  ```plaintext
  API_KEY=your_api_key_here
  ```
### 5. Run the Scripts
Run the following scripts:
```bash
python deploy-flow.py
python execute-flow-local.py
python execute-flow-marketplace.py
```
---
## **Usage**
### Example Input
You have to provide the input in following format.
```python
input_data = {
    "emotion": "Romantic",
    "singer": "Arijit Singh"
}
```

---
## **Dependencies**
- **[mira-sdk](https://pypi.org/project/mira-sdk/)**: To interact with the Mira Marketplace.
- **[python-dotenv](https://pypi.org/project/python-dotenv/)**: To securely load environment variables.
Install all dependencies with:
```bash
pip install mira-sdk python-dotenv
```

---
## **Contributing**
Contributions are welcome! To contribute:
1. Fork the repository.
2. Create a new branch (`feature/your-feature`).
3. Commit your changes.
4. Push the branch and open a pull request.

---
## **License**
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.
ok done tested



