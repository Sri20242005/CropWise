
import './App.css';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import Prediction from './Prediction.jsx';

// Home Page
function Home() {
  return (
    <div className="website">

      {/* Navigation */}
      <nav className="navbar">
        <div className="logo">
          <span className="logo-icon">🌱</span>
          CropWise
        </div>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#technology">Technology</a>
          <a href="#about">About</a>
          <Link to="/predict">Crop Prediction</Link>
          <Link to="/predict" className="nav-button">
            Explore Project
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="hero-section" id="home">
        <div className="hero-content">
          <p className="tagline">
            INTELLIGENT AGRICULTURE • DATA-DRIVEN DECISIONS
          </p>

          <h1>
            Cultivating a
            <span> Smarter Future </span>
            Through Machine Learning
          </h1>

          <p className="hero-description">
            Empowering smarter agricultural decisions through
            intelligent crop recommendations. Analyze soil nutrients
            and environmental conditions to discover crops best suited
            to the given parameters.
          </p>

          <div className="hero-buttons">
            <a href="#technology" className="primary-button">
              Discover Our Technology →
            </a>
            <a href="#about" className="secondary-button">
              Learn More
            </a>
          </div>

          <div className="hero-stats">
            <div>
              <h2>2,200</h2>
              <p>Dataset Records</p>
            </div>

            <div>
              <h2>22</h2>
              <p>Crop Categories</p>
            </div>

            <div>
              <h2>99.55%</h2>
              <p>Test Accuracy</p>
            </div>
          </div>
        </div>

        <div className="hero-image">
          <img
            src="https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200"
            alt="Green agricultural fields"
          />

          <div className="image-card">
            <span>🌿</span>
            <div>
              <h3>Smart Agriculture</h3>
              <p>Powered by Machine Learning</p>
            </div>
          </div>
        </div>
      </section>

      {/* Introduction Section */}
      <section className="intro-section">
        <p className="section-tag">THE IDEA BEHIND CROPWISE</p>

        <h2>
          Turning Agricultural Data Into
          <span> Intelligent Insights</span>
        </h2>

        <p>
          CropWise is a Machine Learning based crop recommendation
          system developed to demonstrate how data science can support
          agricultural decision-making. By learning patterns from
          agricultural data, the system predicts a suitable crop
          category based on seven soil and climate parameters.
        </p>
      </section>

      {/* Features Section */}
      <section className="features-section" id="features">
        <div className="section-heading">
          <p className="section-tag">CORE CAPABILITIES</p>
          <h2>Designed for Smarter Crop Selection</h2>
          <p>
            Combining data analysis, predictive modelling and
            interactive technology in one platform.
          </p>
        </div>

        <div className="feature-cards">
          <div className="feature-card">
            <div className="feature-icon">🌱</div>
            <h3>Intelligent Crop Prediction</h3>
            <p>
              Predict suitable crop categories using nitrogen,
              phosphorus, potassium, temperature, humidity,
              soil pH and rainfall values.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon">🧠</div>
            <h3>Machine Learning Engine</h3>
            <p>
              A Random Forest classification model trained to
              identify relationships between agricultural
              parameters and crop categories.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon">📊</div>
            <h3>Comparative Model Analysis</h3>
            <p>
              Four machine learning algorithms were evaluated
              to identify the best-performing model for this
              classification task.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon">🔬</div>
            <h3>Exploratory Data Analysis</h3>
            <p>
              Dataset inspection, data quality validation,
              statistical summaries and visual exploration
              to understand agricultural patterns.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon">⚙️</div>
            <h3>Model Reusability</h3>
            <p>
              The trained machine learning model is serialized
              using Joblib and stored for integration into
              an application.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon">💻</div>
            <h3>Interactive Web Experience</h3>
            <p>
              A modern web interface designed to make
              agricultural predictions and model insights
              accessible through a user-friendly platform.
            </p>
          </div>
        </div>
      </section>

      {/* Technology Section */}
      <section className="technology-section" id="technology">
        <div className="section-heading">
          <p className="section-tag">OUR MACHINE LEARNING WORKFLOW</p>
          <h2>From Raw Data to Predictive Intelligence</h2>
          <p>
            A structured machine learning pipeline built
            using Python and Scikit-learn.
          </p>
        </div>

        <div className="workflow">
          <div className="workflow-card">
            <span>01</span>
            <h3>Data Understanding</h3>
            <p>
              Explored 2,200 agricultural records covering
              22 crop categories and seven input features.
            </p>
          </div>

          <div className="workflow-card">
            <span>02</span>
            <h3>Data Preparation</h3>
            <p>
              Checked missing values and duplicate records,
              explored feature distributions and prepared
              training and testing datasets.
            </p>
          </div>

          <div className="workflow-card">
            <span>03</span>
            <h3>Model Training</h3>
            <p>
              Trained Logistic Regression, Decision Tree,
              K-Nearest Neighbors and Random Forest classifiers.
            </p>
          </div>

          <div className="workflow-card">
            <span>04</span>
            <h3>Model Evaluation</h3>
            <p>
              Compared model performance on a held-out
              test dataset and selected Random Forest.
            </p>
          </div>

          <div className="workflow-card">
            <span>05</span>
            <h3>Model Deployment Preparation</h3>
            <p>
              Saved the final trained model using Joblib
              for reuse in the prediction application.
            </p>
          </div>
        </div>
      </section>

      {/* Results Section */}
      <section className="results-section" id="results">
        <div className="section-heading">
          <p className="section-tag">MODEL PERFORMANCE</p>
          <h2>Evaluating the Algorithms</h2>
          <p>
            Four classification algorithms were evaluated
            using the same held-out test dataset.
          </p>
        </div>

        <div className="results-table">
          <div className="result-row result-header">
            <span>Algorithm</span>
            <span>Test Accuracy</span>
          </div>

          <div className="result-row">
            <span>Logistic Regression</span>
            <strong>97.27%</strong>
          </div>

          <div className="result-row">
            <span>Decision Tree</span>
            <strong>97.95%</strong>
          </div>

          <div className="result-row">
            <span>K-Nearest Neighbors</span>
            <strong>97.95%</strong>
          </div>

          <div className="result-row best-result">
            <span>Random Forest</span>
            <strong>99.55% 🏆</strong>
          </div>
        </div>

        <p className="result-note">
          Note: These results are from a held-out test split
          of the curated learning dataset. They do not represent
          a guarantee of prediction accuracy under real-world
          farming conditions.
        </p>
      </section>

      {/* Technology Stack */}
      <section className="stack-section">
        <div className="section-heading">
          <p className="section-tag">TECHNOLOGY STACK</p>
          <h2>Built With Modern Technologies</h2>
        </div>

        <div className="stack-list">
          <div><span>🐍</span> Python</div>
          <div><span>🧮</span> NumPy</div>
          <div><span>🐼</span> Pandas</div>
          <div><span>📈</span> Matplotlib</div>
          <div><span>🤖</span> Scikit-learn</div>
          <div><span>💾</span> Joblib</div>
          <div><span>⚛️</span> React</div>
          <div><span>🌐</span> FastAPI</div>
        </div>

        <p className="stack-note">
          Python and Scikit-learn were used for the completed
          machine learning workflow. React and FastAPI are the
          planned technologies for the web application.
        </p>
      </section>

      {/* About Section */}
      <section className="about-section" id="about">
        <div>
          <p className="section-tag">ABOUT THE PROJECT</p>
          <h2>Technology With an Agricultural Purpose</h2>

          <p>
            CropWise demonstrates the application of supervised
            machine learning to an agricultural classification
            problem. It uses a curated crop recommendation dataset
            to learn patterns between soil nutrients, climate
            conditions and crop labels.
          </p>

          <p>
            The project brings together the complete beginner-to-
            intermediate machine learning workflow: data
            understanding, preprocessing, exploratory analysis,
            algorithm comparison, model evaluation and model
            persistence.
          </p>
        </div>

        <div className="about-highlight">
          <h3>Our Objective</h3>
          <p>
            Transform agricultural data into meaningful
            predictions through practical machine learning.
          </p>
          <span>🌾</span>
        </div>
      </section>

      {/* Footer */}
      <footer>
        <div className="footer-logo">🌱 CropWise</div>

        <p>
          Machine Learning Based Crop Recommendation System
        </p>

        <p className="copyright">
          © 2026 CropWise. Built as an educational machine
          learning project.
        </p>
      </footer>

    </div>
  );
}

// Main Application with Routing
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/predict" element={<Prediction />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
