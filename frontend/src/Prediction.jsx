
import { useState } from 'react';
import { Link } from 'react-router-dom';
import './Prediction.css';

const API_URL =
    import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

function Prediction() {
    const [formData, setFormData] = useState({
        N: '',
        P: '',
        K: '',
        temperature: '',
        humidity: '',
        ph: '',
        rainfall: ''
    });

    const [result, setResult] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    function handleChange(event) {
        const { name, value } = event.target;

        setFormData({
            ...formData,
            [name]: value
        });

        setResult('');
        setError('');
    }

    async function handleSubmit(event) {
        event.preventDefault();

        setLoading(true);
        setResult('');
        setError('');

        try {
            const inputData = {
                N: Number(formData.N),
                P: Number(formData.P),
                K: Number(formData.K),
                temperature: Number(formData.temperature),
                humidity: Number(formData.humidity),
                ph: Number(formData.ph),
                rainfall: Number(formData.rainfall)
            };

            const response = await fetch(`${API_URL}/predict`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(inputData)
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail
                        ? JSON.stringify(data.detail)
                        : 'Unable to generate prediction.'
                );
            }

            setResult(data.recommended_crop);

        } catch (err) {
            console.error('Prediction error:', err);

            setError(
                'Unable to connect to the prediction service. Please check whether the backend is running.'
            );
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="prediction-page">

            <Link to="/" className="back-home">
                ← Back to Home
            </Link>

            <div className="prediction-header">
                <p className="prediction-tag">SMART AGRICULTURE</p>

                <h1>Discover the Right Crop for Your Land</h1>

                <p>
                    Enter your soil nutrients and environmental conditions
                    to get a machine learning based crop recommendation.
                </p>
            </div>

            <form className="prediction-form" onSubmit={handleSubmit}>

                <h2>Soil Nutrient Parameters</h2>

                <div className="prediction-grid">

                    <div className="prediction-field">
                        <label>Nitrogen (N)</label>
                        <input
                            type="number"
                            name="N"
                            placeholder="Enter nitrogen value"
                            value={formData.N}
                            onChange={handleChange}
                            min="0"
                            step="any"
                            required
                        />
                        <small>Nitrogen content in soil (kg/ha)</small>
                    </div>

                    <div className="prediction-field">
                        <label>Phosphorus (P)</label>
                        <input
                            type="number"
                            name="P"
                            placeholder="Enter phosphorus value"
                            value={formData.P}
                            onChange={handleChange}
                            min="0"
                            step="any"
                            required
                        />
                        <small>Phosphorus content in soil (kg/ha)</small>
                    </div>

                    <div className="prediction-field">
                        <label>Potassium (K)</label>
                        <input
                            type="number"
                            name="K"
                            placeholder="Enter potassium value"
                            value={formData.K}
                            onChange={handleChange}
                            min="0"
                            step="any"
                            required
                        />
                        <small>Potassium content in soil (kg/ha)</small>
                    </div>

                </div>

                <div className="form-divider"></div>

                <h2>Environmental Parameters</h2>

                <div className="prediction-grid">

                    <div className="prediction-field">
                        <label>Temperature (°C)</label>
                        <input
                            type="number"
                            name="temperature"
                            placeholder="Enter temperature"
                            value={formData.temperature}
                            onChange={handleChange}
                            step="any"
                            required
                        />
                        <small>Average temperature</small>
                    </div>

                    <div className="prediction-field">
                        <label>Humidity (%)</label>
                        <input
                            type="number"
                            name="humidity"
                            placeholder="Enter humidity"
                            value={formData.humidity}
                            onChange={handleChange}
                            min="0"
                            max="100"
                            step="any"
                            required
                        />
                        <small>Relative humidity</small>
                    </div>

                    <div className="prediction-field">
                        <label>Soil pH</label>
                        <input
                            type="number"
                            name="ph"
                            placeholder="Enter soil pH"
                            value={formData.ph}
                            onChange={handleChange}
                            min="0"
                            max="14"
                            step="any"
                            required
                        />
                        <small>Soil acidity or alkalinity</small>
                    </div>

                    <div className="prediction-field">
                        <label>Rainfall (mm)</label>
                        <input
                            type="number"
                            name="rainfall"
                            placeholder="Enter rainfall"
                            value={formData.rainfall}
                            onChange={handleChange}
                            min="0"
                            step="any"
                            required
                        />
                        <small>Rainfall amount in millimeters</small>
                    </div>

                </div>

                <button
                    type="submit"
                    className="predict-button"
                    disabled={loading}
                >
                    {loading
                        ? 'Analyzing...'
                        : 'Analyze & Recommend Crop →'}
                </button>

                {result && (
                    <div className="prediction-result">
                        <p>Recommended Crop</p>
                        <h2>🌱 {result}</h2>
                        <p>
                            Based on the seven parameters you provided,
                            our Random Forest model recommends this crop.
                        </p>
                    </div>
                )}

                {error && (
                    <p className="prediction-error">
                        {error}
                    </p>
                )}

            </form>
        </div>
    );
}

export default Prediction;
