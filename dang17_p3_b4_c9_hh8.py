import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang17_p3_b4_c9_hh8(self):
    # Dạng 17: Ứng dụng thực tiễn - Tính khoảng cách đặt máy chiếu bằng tam giác vuông đồng dạng
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (4, '2,4', '3,3', '1,2', '1,65', '5,5'),
            (5, '2,5', '3,2', '1,25', '1,6', '6,4'),
            (3, '1,8', '2,7', '0,9', '1,35', '4,5'),
            (6, '2,4', '3,6', '1,2', '1,8', 9),
            (4, '1,6', '2,8', '0,8', '1,4', 7),
            (5, '2,0', '3,0', '1,0', '1,5', '7,5')
        ]
        d1, w1, w2, nua_w1, nua_w2, d2 = random.choice(bo_so)
        kq_str = str(d2)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (H) at (2.8,0);\n"
            "\\coordinate (A) at (2.8,1.2);\n"
            "\\coordinate (B) at (2.8,-1.2);\n"
            "\\coordinate (K) at (4.5,0);\n"
            "\\coordinate (C) at (4.5,1.93);\n"
            "\\coordinate (D) at (4.5,-1.93);\n"
            "\\draw[line width=1pt] (O)--(C) (O)--(D) (A)--(B) (C)--(D);\n"
            "\\draw[line width=1pt, dashed] (O)--(K);\n"
            "\\fill (O) circle (1pt) node[left] {$O$};\n"
            "\\fill (H) circle (1pt) node[above left] {$H$};\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (K) circle (1pt) node[right] {$K$};\n"
            "\\fill (C) circle (1pt) node[above right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below right] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Một máy chiếu đặt tại $O$ cách màn chiếu một khoảng $OH = %s\\text{ m}$ tạo ra một khung hình chữ nhật có chiều rộng $AB = %s\\text{ m}$. Người ta muốn di chuyển máy chiếu ra xa hơn đến vị trí cách màn chiếu một khoảng $OK$ để thu được khung hình có chiều rộng $CD = %s\\text{ m}$ (các tia sáng từ thấu kính $O$ tạo thành các tam giác vuông $\\triangle OHA$ và $\\triangle OKC$ đồng dạng với nhau như hình vẽ). Hỏi khoảng cách $OK$ từ máy chiếu đến màn chiếu là bao nhiêu mét?%s'''
                         % (d1, w1, w2, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì trục chính $OK$ vuông góc với màn chiếu tại trung điểm của chiều rộng khung hình nên:\\\\
$HA = \\dfrac{AB}{2} = \\dfrac{%s}{2} = %s\\text{ m}$ và $KC = \\dfrac{CD}{2} = \\dfrac{%s}{2} = %s\\text{ m}$.\\\\
Xét hai tam giác vuông $\\triangle OHA$ (vuông tại $H$) và $\\triangle OKC$ (vuông tại $K$) có góc nhọn $\\widehat{HOA}$ chung.\\\\
Do đó $\\triangle OHA \\backsim \\triangle OKC$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{OK}{OH} = \\dfrac{KC}{HA}$.\\\\
Vậy khoảng cách mới từ máy chiếu đến màn chiếu là:\\\\
$OK = \\dfrac{OH \\cdot KC}{HA} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ m}$.'''
                   % (w1, nua_w1, w2, nua_w2, d1, nua_w2, nua_w1, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
