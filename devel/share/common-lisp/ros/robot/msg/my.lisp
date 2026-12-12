; Auto-generated. Do not edit!


(cl:in-package robot-msg)


;//! \htmlinclude my.msg.html

(cl:defclass <my> (roslisp-msg-protocol:ros-message)
  ((Nom
    :reader Nom
    :initarg :Nom
    :type cl:string
    :initform "")
   (Prenom
    :reader Prenom
    :initarg :Prenom
    :type cl:string
    :initform "")
   (age
    :reader age
    :initarg :age
    :type cl:fixnum
    :initform 0)
   (score
    :reader score
    :initarg :score
    :type cl:integer
    :initform 0)
   (Time
    :reader Time
    :initarg :Time
    :type cl:float
    :initform 0.0))
)

(cl:defclass my (<my>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <my>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'my)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name robot-msg:<my> is deprecated: use robot-msg:my instead.")))

(cl:ensure-generic-function 'Nom-val :lambda-list '(m))
(cl:defmethod Nom-val ((m <my>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader robot-msg:Nom-val is deprecated.  Use robot-msg:Nom instead.")
  (Nom m))

(cl:ensure-generic-function 'Prenom-val :lambda-list '(m))
(cl:defmethod Prenom-val ((m <my>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader robot-msg:Prenom-val is deprecated.  Use robot-msg:Prenom instead.")
  (Prenom m))

(cl:ensure-generic-function 'age-val :lambda-list '(m))
(cl:defmethod age-val ((m <my>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader robot-msg:age-val is deprecated.  Use robot-msg:age instead.")
  (age m))

(cl:ensure-generic-function 'score-val :lambda-list '(m))
(cl:defmethod score-val ((m <my>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader robot-msg:score-val is deprecated.  Use robot-msg:score instead.")
  (score m))

(cl:ensure-generic-function 'Time-val :lambda-list '(m))
(cl:defmethod Time-val ((m <my>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader robot-msg:Time-val is deprecated.  Use robot-msg:Time instead.")
  (Time m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <my>) ostream)
  "Serializes a message object of type '<my>"
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'Nom))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'Nom))
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'Prenom))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'Prenom))
  (cl:write-byte (cl:ldb (cl:byte 8 0) (cl:slot-value msg 'age)) ostream)
  (cl:write-byte (cl:ldb (cl:byte 8 0) (cl:slot-value msg 'score)) ostream)
  (cl:write-byte (cl:ldb (cl:byte 8 8) (cl:slot-value msg 'score)) ostream)
  (cl:write-byte (cl:ldb (cl:byte 8 16) (cl:slot-value msg 'score)) ostream)
  (cl:write-byte (cl:ldb (cl:byte 8 24) (cl:slot-value msg 'score)) ostream)
  (cl:let ((bits (roslisp-utils:encode-single-float-bits (cl:slot-value msg 'Time))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) bits) ostream))
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <my>) istream)
  "Deserializes a message object of type '<my>"
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'Nom) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:slot-value msg 'Nom) __ros_str_idx) (cl:code-char (cl:read-byte istream)))))
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'Prenom) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:slot-value msg 'Prenom) __ros_str_idx) (cl:code-char (cl:read-byte istream)))))
    (cl:setf (cl:ldb (cl:byte 8 0) (cl:slot-value msg 'age)) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 0) (cl:slot-value msg 'score)) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 8) (cl:slot-value msg 'score)) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 16) (cl:slot-value msg 'score)) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 24) (cl:slot-value msg 'score)) (cl:read-byte istream))
    (cl:let ((bits 0))
      (cl:setf (cl:ldb (cl:byte 8 0) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) bits) (cl:read-byte istream))
    (cl:setf (cl:slot-value msg 'Time) (roslisp-utils:decode-single-float-bits bits)))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<my>)))
  "Returns string type for a message object of type '<my>"
  "robot/my")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'my)))
  "Returns string type for a message object of type 'my"
  "robot/my")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<my>)))
  "Returns md5sum for a message object of type '<my>"
  "0346a09e3a60b2820776177f8ccd11f5")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'my)))
  "Returns md5sum for a message object of type 'my"
  "0346a09e3a60b2820776177f8ccd11f5")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<my>)))
  "Returns full string definition for message of type '<my>"
  (cl:format cl:nil "string Nom~%string Prenom~%uint8 age~%uint32 score~%float32 Time~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'my)))
  "Returns full string definition for message of type 'my"
  (cl:format cl:nil "string Nom~%string Prenom~%uint8 age~%uint32 score~%float32 Time~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <my>))
  (cl:+ 0
     4 (cl:length (cl:slot-value msg 'Nom))
     4 (cl:length (cl:slot-value msg 'Prenom))
     1
     4
     4
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <my>))
  "Converts a ROS message object to a list"
  (cl:list 'my
    (cl:cons ':Nom (Nom msg))
    (cl:cons ':Prenom (Prenom msg))
    (cl:cons ':age (age msg))
    (cl:cons ':score (score msg))
    (cl:cons ':Time (Time msg))
))
