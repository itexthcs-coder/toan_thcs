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

def bt_dang18_p3_b3_c1_ds7(self):
    # Dạng 18: Bài toán ứng dụng Thiên văn học - Thời gian ánh sáng truyền từ Mặt Trời đến các hành tinh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        hanh_tinh, dist_coeff, dist_exp, ans_sec = random.choice([
            ('Sao Thủy', '5,79', 7, 193),
            ('Sao Kim', '1,08', 8, 360),
            ('Trái Đất', '1,5', 8, 500),
            ('Sao Hỏa', '2,28', 8, 760),
            ('Sao Mộc', '7,77', 8, 2590)
        ])
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (S) at (0,0);
\\coordinate (P) at (6.5,0);
\\draw[line width=1pt, ->] (0.5,0)--(6.1,0);
\\fill (S) circle (4pt) node[below=4pt] {Mặt Trời};
\\fill (P) circle (2.5pt) node[below=4pt] {%s};
\\node[above] at (3.3,0.1) {$d \\approx %s \\cdot 10^{%s}\\text{ km}$};
\\end{tikzpicture}
\\end{center}''' % (hanh_tinh, dist_coeff, dist_exp))
        
        noidungcauhoi = ('''Ánh sáng truyền đi trong chân không với vận tốc khoảng $3 \\cdot 10^5\\text{ km/s}$. Biết khoảng cách từ Mặt Trời đến %s khoảng $%s \\cdot 10^{%s}\\text{ km}$. Hỏi ánh sáng từ Mặt Trời mất khoảng bao nhiêu giây để truyền tới %s?\\\\
%s'''
                         % (hanh_tinh, dist_coeff, dist_exp, hanh_tinh, hinh_ve))
        
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(ans_sec))
        
        exp_diff = dist_exp - 5
        coeff_div = Decimal(dist_coeff.replace(',', '.')) / Decimal(3)
        coeff_div_str = str(coeff_div).replace('.', ',')
        
        loigiai = ('''Thời gian ánh sáng truyền từ Mặt Trời đến %s là:\\\\
$t = \\dfrac{%s \\cdot 10^{%s}}{3 \\cdot 10^5} = \\left(\\dfrac{%s}{3}\\right) \\cdot \\left(10^{%s} : 10^5\\right) = %s \\cdot 10^{%s - 5} = %s \\cdot 10^{%s} = %s$ (giây).'''
                   % (hanh_tinh,
                      dist_coeff, dist_exp, dist_coeff, dist_exp, coeff_div_str, dist_exp, coeff_div_str, exp_diff, ans_sec))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
