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


def bt_dang7_p3_b4_c9_hh8(self):
    # Dạng 7: Hai đường vuông góc hạ từ hai điểm trên hai cạnh của một góc nhọn
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (10, 5, 3, 6),
            (12, 6, 4, 8),
            (15, 5, 2, 6),
            (8, 4, 3, 6),
            (14, 7, 5, 10),
            (9, 6, 4, 6),
            (15, 9, 6, 10)
        ]
        ob, oc, oh, ok = random.choice(bo_so)
        kq_str = str(ok)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (5,0);\n"
            "\\coordinate (Y) at (3.5,3.5);\n"
            "\\coordinate (B) at (4.2,0);\n"
            "\\coordinate (C) at (2.1,2.1);\n"
            "\\coordinate (H) at (2.1,0);\n"
            "\\coordinate (K) at ($(O)!(B)!(Y)$);\n"
            "\\draw[line width=1pt, ->] (O)--(X) node[below] {$x$};\n"
            "\\draw[line width=1pt, ->] (O)--(Y) node[above left] {$y$};\n"
            "\\draw[line width=1pt] (C)--(H) (B)--(K);\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (C) circle (1pt) node[above left] {$C$};\n"
            "\\fill (H) circle (1pt) node[below] {$H$};\n"
            "\\fill (K) circle (1pt) node[above left] {$K$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho góc nhọn $xOy$. Trên tia $Ox$ lấy điểm $B$ sao cho $OB = %s\\text{ cm}$, trên tia $Oy$ lấy điểm $C$ sao cho $OC = %s\\text{ cm}$. Kẻ $CH \\perp Ox$ tại $H$ và $BK \\perp Oy$ tại $K$. Biết $OH = %s\\text{ cm}$, tính độ dài đoạn thẳng $OK$ (đơn vị: $\\text{cm}$).%s'''
                         % (ob, oc, oh, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Xét hai tam giác vuông $\\triangle OHC$ (vuông tại $H$) và $\\triangle OKB$ (vuông tại $K$) có góc nhọn $\\widehat{O}$ chung.\\\\
Do đó $\\triangle OHC \\backsim \\triangle OKB$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra $\\dfrac{OH}{OK} = \\dfrac{OC}{OB}$.\\\\
Thay số đã biết vào tỉ lệ thức trên, ta được:\\\\
$OK = \\dfrac{OH \\cdot OB}{OC} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$.'''
                   % (oh, ob, oc, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
