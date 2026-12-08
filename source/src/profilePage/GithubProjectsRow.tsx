import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import './ContinueWatching.css';
import './posterCards.css';
import { cardHover, staggerContainer, fadeSlideUp } from '../motion';
import { githubProjectsData } from '../data/constants';

const firstSentence = (s: string) => {
  const m = s.match(/^.*?[.!?](\s|$)/);
  return (m ? m[0] : s).trim();
};

// First row on every profile page: every project repo on her GitHub, ranked.
const GithubProjectsRow: React.FC = () => (
  <div className="continue-watching-row github-projects-row">
    <h2 className="row-title">
      Top 10 GitHub Projects <Link to="/github-projects" className="row-see-all">See all &rsaquo;</Link>
    </h2>
    <div className="card-row-viewport">
      <motion.div className="card-row top10" variants={staggerContainer(0.06)} initial="hidden" animate="visible">
        {githubProjectsData.map((p, i) => (
          <motion.div className="top10-item" key={p.title} variants={fadeSlideUp}>
            <span className="top10-rank" aria-hidden="true">{i + 1}</span>
            <motion.a
              href={p.websiteUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="pick-card"
              aria-label={`${p.title}: ${p.category ?? ''} (GitHub)`}
              {...cardHover}
            >
              <img src={p.image} alt="" className="pick-image" draggable={false} />
              <div className="overlay">
                <div className="pick-label">
                  {p.title}
                  {p.category && <span className="pick-sub">{p.category}</span>}
                  <span className="pick-desc">{firstSentence(p.description)}</span>
                </div>
              </div>
            </motion.a>
          </motion.div>
        ))}
      </motion.div>
    </div>
  </div>
);

export default GithubProjectsRow;
