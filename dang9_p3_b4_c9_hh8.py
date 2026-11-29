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


def bt_dang9_p3_b4_c9_hh8(self):
    # Dạng 9: Tính độ dài đường cao ứng với cạnh bên của tam giác cân
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (10, 12, 6, 8),
            (10, 16, 8, 6),
            (5, 6, 3, 4),
            (5, 8, 4, 3),
            (13, 10, 5, 12),
            (13, 24, 12, 5)
        ]
        ab, bc, bh, ah = random.choice(bo_so)
        bk_val = Rational(ah * bc, ab)
        number = Decimal(float(bk_val))
        kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) if bk_val != int(bk_val) else Decimal(int(bk_val))
        kq_str = str(kq).replace('.', ',')
        if ',' in kq_str:
            kq_str = kq_str.rstrip('0').rstrip(',')
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (B) at (0,0);\n"
            "\\coordinate (C) at (4,0);\n"
            "\\coordinate (A) at (2,3.5);\n"
            "\\coordinate (H) at (2,0);\n"
            "\\coordinate (K) at ($(A)!(B)!(C)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (B)--(K);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (H) circle (1pt) node[below] {$H$};\n"
            "\\fill (K) circle (1pt) node[above right] {$K$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho tam giác $ABC$ cân tại $A$ có $AB = AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Kẻ các đường cao $AH$ và $BK$. Tính độ dài đoạn thẳng $BK$ (đơn vị: $\\text{cm}$, làm tròn đến chữ số thập phân thứ hai nếu cần).%s'''
                         % (ab, bc, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì tam giác $ABC$ cân tại $A$ nên đường cao $AH$ đồng thời là đường trung tuyến, suy ra $BH = HC = \\dfrac{BC}{2} = %s\\text{ cm}$.\\\\
Áp dụng định lí Pythagore cho tam giác $ABH$ vuông tại $H$, ta có:\\\\
$AH^2 = AB^2 - BH^2 = %s^2 - %s^2 = %s$, suy ra $AH = %s\\text{ cm}$.\\\\
Xét hai tam giác vuông $\\triangle BKC$ (vuông tại $K$) và $\\triangle AHC$ (vuông tại $H$) có góc nhọn $\\widehat{C}$ chung.\\\\
Do đó $\\triangle BKC \\backsim \\triangle AHC$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{BK}{AH} = \\dfrac{BC}{AC}$, hay $BK = \\dfrac{AH \\cdot BC}{AC} = \\dfrac{%s \\cdot %s}{%s} \\approx %s\\text{ cm}$.'''
                   % (bh, ab, bh, ab**2 - bh**2, ah, ah, bc, ab, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
