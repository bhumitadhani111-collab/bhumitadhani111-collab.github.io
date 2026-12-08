import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import './ContinueWatching.css';
import { cardHover, staggerContainer, fadeSlideUp } from '../motion';
import { githubProjectsData } from '../data/constants';

// First row on every profile page: every project repo on her GitHub.
const GithubProjectsRow: React.FC = () => (
  <div className="continue-watching-row github-projects-row">
    <h2 className="row-title">
      GitHub Projects <Link to="/github-projects" className="row-see-all">See all &rsaquo;</Link>
    </h2>
    <div className="card-row-viewport">
      <motion.div className="card-row" variants={staggerContainer(0.06)} initial="hidden" animate="visible">
        {githubProjectsData.map(p => (
          <motion.a
            key={p.title}
            href={p.websiteUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="pick-card"
            title={p.description}
            variants={fadeSlideUp}
            {...cardHover}
          >
            <img src={p.image} alt={p.title} className="pick-image" draggable={false} />
            <div className="overlay">
              <div className="pick-label">
                {p.title}
                {p.category && <span className="pick-sub">{p.category}</span>}
              </div>
            </div>
          </motion.a>
        ))}
      </motion.div>
    </div>
  </div>
);

export default GithubProjectsRow;
