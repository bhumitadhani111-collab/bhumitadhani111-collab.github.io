import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import './ContactMe.css';
import {
  FaEnvelope,
  FaCoffee,
  FaLinkedin,
  FaPhoneAlt,
  FaFileAlt,
  FaGithub
} from 'react-icons/fa';
import { ContactMe as IContactMe } from '../types';
import { contactInfo, RESUME_URL, GITHUB_URL } from '../data/constants';
import { buttonTap, fadeSlideUp } from '../motion';

const ContactMe: React.FC = () => {
  const [userData, setUserData] = useState<IContactMe>();

  useEffect(() => {
    async function fetchUserData() {
      const data = contactInfo;
      setUserData(data);
    }

    fetchUserData();
  }, []);

  if (!userData) return <div>Loading...</div>;

  return (
    <div className="contact-container">
      <div className="contact-wrapper">
        {/* LinkedIn Badge */}
        <motion.div
          className="linkedin-badge-custom glass"
          initial="hidden"
          animate="visible"
          variants={fadeSlideUp}
        >
          <div className="badge-avatar badge-initials" aria-hidden="true">BT</div>
          <div className="badge-content">
            <h3 className="badge-name">{userData?.name}</h3>
            <p className="badge-title">{userData.title}</p>
            <p className="badge-description">{userData.summary}</p>
            <p className="badge-company">{userData.companyUniversity}</p>
            <motion.a
              href={userData.linkedinLink}
              target="_blank"
              rel="noopener noreferrer"
              className="badge-link"
              {...buttonTap}
            >
              <FaLinkedin className="linkedin-icon" /> View Profile
            </motion.a>
          </div>
        </motion.div>
        <p className="contact-invite">
          I'm always up for a chat about AI products, or a coffee in New York. Feel free to reach out <FaCoffee className="coffee-icon" />
        </p>
        <p className="contact-invite">
          <a href={`mailto:${userData.email}`} className="contact-line">{userData.email}</a>
          {' · '}
          <a href={`tel:${userData.phoneNumber.replace(/[^+\d]/g, '')}`} className="contact-line">{userData.phoneNumber}</a>
        </p>
      </div>

      {/* Footer */}
      <footer className="contact-footer glass">
        <div className="social-icons">
          <a href={`mailto:${userData.email}`} aria-label="Email">
            <FaEnvelope />
          </a>
          <a href={userData.linkedinLink} target="_blank" rel="noreferrer" aria-label="LinkedIn">
            <FaLinkedin />
          </a>
          <a href={GITHUB_URL} target="_blank" rel="noreferrer" aria-label="GitHub">
            <FaGithub />
          </a>
          <a href={`tel:${userData.phoneNumber.replace(/[^+\d]/g, '')}`} aria-label="Phone">
            <FaPhoneAlt />
          </a>
          <a href={RESUME_URL} target="_blank" rel="noreferrer" aria-label="Resume">
            <FaFileAlt />
          </a>
        </div>
        <p className="footer-text white-only">© {new Date().getFullYear()} Bhumi Tadhani. All rights reserved.</p>
      </footer>
    </div>
  );
};

export default ContactMe;
