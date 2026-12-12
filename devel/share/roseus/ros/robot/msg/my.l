;; Auto-generated. Do not edit!


(when (boundp 'robot::my)
  (if (not (find-package "ROBOT"))
    (make-package "ROBOT"))
  (shadow 'my (find-package "ROBOT")))
(unless (find-package "ROBOT::MY")
  (make-package "ROBOT::MY"))

(in-package "ROS")
;;//! \htmlinclude my.msg.html


(defclass robot::my
  :super ros::object
  :slots (_Nom _Prenom _age _score _Time ))

(defmethod robot::my
  (:init
   (&key
    ((:Nom __Nom) "")
    ((:Prenom __Prenom) "")
    ((:age __age) 0)
    ((:score __score) 0)
    ((:Time __Time) 0.0)
    )
   (send-super :init)
   (setq _Nom (string __Nom))
   (setq _Prenom (string __Prenom))
   (setq _age (round __age))
   (setq _score (round __score))
   (setq _Time (float __Time))
   self)
  (:Nom
   (&optional __Nom)
   (if __Nom (setq _Nom __Nom)) _Nom)
  (:Prenom
   (&optional __Prenom)
   (if __Prenom (setq _Prenom __Prenom)) _Prenom)
  (:age
   (&optional __age)
   (if __age (setq _age __age)) _age)
  (:score
   (&optional __score)
   (if __score (setq _score __score)) _score)
  (:Time
   (&optional __Time)
   (if __Time (setq _Time __Time)) _Time)
  (:serialization-length
   ()
   (+
    ;; string _Nom
    4 (length _Nom)
    ;; string _Prenom
    4 (length _Prenom)
    ;; uint8 _age
    1
    ;; uint32 _score
    4
    ;; float32 _Time
    4
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _Nom
       (write-long (length _Nom) s) (princ _Nom s)
     ;; string _Prenom
       (write-long (length _Prenom) s) (princ _Prenom s)
     ;; uint8 _age
       (write-byte _age s)
     ;; uint32 _score
       (write-long _score s)
     ;; float32 _Time
       (sys::poke _Time (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _Nom
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _Nom (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; string _Prenom
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _Prenom (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; uint8 _age
     (setq _age (sys::peek buf ptr- :char)) (incf ptr- 1)
   ;; uint32 _score
     (setq _score (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; float32 _Time
     (setq _Time (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get robot::my :md5sum-) "0346a09e3a60b2820776177f8ccd11f5")
(setf (get robot::my :datatype-) "robot/my")
(setf (get robot::my :definition-)
      "string Nom
string Prenom
uint8 age
uint32 score
float32 Time

")



(provide :robot/my "0346a09e3a60b2820776177f8ccd11f5")


