# data_model.py

AEROPONICS_CLASSES = [
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

class KnowledgeBase:
    @staticmethod
    def get_info(disease_raw_name):
        """
        Retrieves detailed information for a specific disease.
        :param disease_raw_name: The raw folder name string from the dataset.
        :return: display_name (clean string) and a dictionary of info.
        """
        
        display_name = disease_raw_name.replace("___", " - ").replace("_", " ")
        
        info = {
            'color': '#00acc1', 
            'symptoms': 'Detected an unknown cellular anomaly. The problem is non-specific.',
            'cure_action': 'Check nutrient solution EC and pH levels immediately.',
            'organic_action': 'Isolate the affected plant and flush the chamber with plain water.'
        }

        name_lower = disease_raw_name.lower()
        
        if 'healthy' in name_lower:
            info['color'] = '#4caf50'
            info['symptoms'] = 'Plant is vibrant. Roots are white, fuzzy, and healthy.'
            info['cure_action'] = 'Maintain current misting cycle (e.g., 30s ON / 5m OFF).'
            info['organic_action'] = 'Ensure constant dissolved oxygen (DO) levels above 6ppm.'
        elif 'bacterial' in name_lower or 'spot' in name_lower:
            info['color'] = '#ff9800'
            info['symptoms'] = 'Small, angular, water-soaked spots on leaves. Spreads via mist.'
            info['cure_action'] = 'Immediately remove infected parts. Apply mild hydrogen peroxide to the reservoir.'
            info['organic_action'] = 'Use Bacillus subtilis (Beneficial bacteria) in the nutrient mix.'
        elif 'blight' in name_lower or 'rot' in name_lower:
            info['color'] = '#f44336'
            info['symptoms'] = 'Dark, necrotic lesions on foliage, leading to rapid tissue decay.'
            info['cure_action'] = 'Reduce chamber temperature and humidity. Apply a systemic fungicide only to the affected area.'
            info['organic_action'] = 'Ensure no nutrient solution is splashing directly onto the leaves.'
        elif 'mold' in name_lower or 'mildew' in name_lower:
            info['color'] = '#9e9e9e' 
            info['symptoms'] = 'White or grayish powdery growth on the leaf surface.'
            info['cure_action'] = 'Increase airflow and ventilation (Fans ON more frequently). Lower relative humidity (RH).'
            info['organic_action'] = 'Spray a solution of baking soda and soap, or neem oil extract.'
        elif 'mite' in name_lower or 'aphid' in name_lower:
            info['color'] = '#795548'
            info['symptoms'] = 'Tiny, fast-moving pests or webbing on the underside of leaves.'
            info['cure_action'] = 'Apply natural Pyrethrins. Check all new plants for pests before chamber entry.'
            info['organic_action'] = 'Introduce beneficial predatory insects like ladybugs (in isolated chambers).'
        elif 'virus' in name_lower:
            info['color'] = '#2196f3'
            info['symptoms'] = 'Stunted growth, yellowing, and leaf curling. No chemical cure available.'
            info['cure_action'] = 'Remove and destroy the entire plant immediately to prevent spread. Sterilize tools.'
            info['organic_action'] = 'Ensure pests (like aphids) are completely controlled, as they spread viruses.'


        return display_name, info