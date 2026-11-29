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


def bt_dang15_p3_b4_c9_hh8(self):
    # Dạng 15: Bài toán kết hợp hình vuông và tam giác vuông có đường cao là cạnh hình vuông
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (12, 9, 15, 25, 150),
            (24, 18, 30, 50, 600),
            (36, 27, 45, 75, 1350),
            (12, 16, 20, 25, 150),
            (24, 32, 40, 50, 600)
        ]
        ad, be, ah, hf, s_ahf = random.choice(bo_so)
        kq_str = str(s_ahf)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (D) at (0,0);\n"
            "\\coordinate (C) at (2.4,0);\n"
            "\\coordinate (B) at (2.4,2.4);\n"
            "\\coordinate (A) at (0,2.4);\n"
            "\\coordinate (E) at (2.4,0.6);\n"
            "\\coordinate (F) at (3.2,0);\n"
            "\\coordinate (H) at (-1.8,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(F) (A)--(H) (H)--(C);\n"
            "\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (E) circle (1pt) node[right] {$E$};\n"
            "\\fill (F) circle (1pt) node[below right] {$F$};\n"
            "\\fill (H) circle (1pt) node[below left] {$H$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho hình vuông $ABCD$ cạnh $%s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $E$ sao cho $BE = %s\\text{ cm}$. Tia $AE$ cắt đường thẳng $CD$ tại $F$. Trên tia đối của tia $CD$ lấy điểm $H$ sao cho $\\widehat{HAF} = 90^\\circ$. Tính diện tích tam giác $AHF$ (đơn vị: $\\text{cm}^2$).%s'''
                         % (ad, be, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì $ABCD$ là hình vuông nên $\\widehat{BAD} = \\widehat{HAF} = 90^\\circ$, suy ra $\\widehat{BAE} = \\widehat{DAH}$ (cùng phụ với $\\widehat{DAE}$).\\\\
Xét hai tam giác vuông $\\triangle ABE$ (vuông tại $B$) và $\\triangle ADH$ (vuông tại $D$) có $\\widehat{BAE} = \\widehat{DAH}$ và $AB = AD = %s\\text{ cm}$.\\\\
Do đó $\\triangle ABE = \\triangle ADH$ (cạnh góc vuông – góc nhọn kề), suy ra $DH = BE = %s\\text{ cm}$.\\\\
Áp dụng định lí Pythagore cho tam giác $ADH$ vuông tại $D$, ta có:\\\\
$AH^2 = AD^2 + DH^2 = %s^2 + %s^2 = %s$.\\\\
Xét tam giác $AHF$ vuông tại $A$ có đường cao $AD$, ta có $\\triangle HDA \\backsim \\triangle HAF$ (chung góc nhọn $\\widehat{H}$).\\\\
Suy ra $\\dfrac{HD}{HA} = \\dfrac{HA}{HF} \\Rightarrow HF = \\dfrac{AH^2}{HD} = \\dfrac{%s}{%s} = %s\\text{ cm}$.\\\\
Vậy diện tích tam giác $AHF$ là $S_{AHF} = \\dfrac{1}{2} \\cdot AD \\cdot HF = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.'''
                   % (ad, be, ad, be, ah**2, ah**2, be, hf, ad, hf, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
