import { useEffect, useState } from "react";
import Navbar from "../components/Navbar";
import PlaceCard from "../components/PlaceCard";
import apiClient from "../api/client";
import { motion } from "framer-motion";

function HomePage() {
  const [places, setPlaces] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    apiClient
      .get("/places")
      .then((res) => setPlaces(res.data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <div className="text-center py-12 px-4">
        <h1 className="font-heading text-4xl md:text-5xl text-darkbrown mb-3">
          Pakistan Heritage Explorer AI
        </h1>
        <p className="font-body text-lg text-accentblue">
          Explore Pakistan Through AI
        </p>
      </div>

      <div className="max-w-6xl mx-auto px-6 pb-16">
        {loading && (
          <p className="text-center text-gray-500">Loading historical places...</p>
        )}
        {error && (
          <p className="text-center text-red-600">
            Failed to load places: {error}. Is the backend running on port 8000?
          </p>
        )}
        {!loading && !error && (
  <motion.div
    initial="hidden"
    animate="visible"
    variants={{
      hidden: {},
      visible: { transition: { staggerChildren: 0.06 } },
    }}
    className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6"
  >
    {places.map((place) => (
      <motion.div
        key={place.id}
        variants={{
          hidden: { opacity: 0, y: 20 },
          visible: { opacity: 1, y: 0 },
        }}
      >
        <PlaceCard place={place} />
      </motion.div>
    ))}
  </motion.div>
    )}
      </div>

      <footer className="text-center py-6 text-sm text-gray-500 border-t border-sand">
        Built by Malik Ahsan Nasar — Pakistan Heritage Explorer AI
      </footer>
    </div>
  );
}

export default HomePage;