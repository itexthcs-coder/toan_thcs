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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang12_p4_b2_c2_ds7(self):
    # Dạng 12: Hình chữ nhật và hình vuông có cùng chu vi, tính đường chéo hình vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        pairs = [(14, 4), (13, 5), (15, 7), (16, 6), (17, 9), (18, 8), (19, 7)]
        cd, cr = random.choice(pairs)
        cv = 2 * (cd + cr)
        canh_hv = cv // 4
        duong_cheo_sq = 2 * (canh_hv ** 2)
        
        dc_exact = Decimal(str(math.sqrt(duong_cheo_sq)))
        dc_round = str(dc_exact.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (3.2,0);\n'
            '\\coordinate (C) at (3.2,1.4);\n'
            '\\coordinate (D) at (0,1.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\node[below] at (1.6,0) {$%s\\text{ cm}$};\n'
            '\\node[right] at (3.2,0.7) {$%s\\text{ cm}$};\n'
            '\\coordinate (E) at (5,0);\n'
            '\\coordinate (F) at (7.2,0);\n'
            '\\coordinate (G) at (7.2,2.2);\n'
            '\\coordinate (H) at (5,2.2);\n'
            '\\draw[line width=1pt] (E)--(F)--(G)--(H)--cycle;\n'
            '\\draw[line width=1pt, dashed] (E)--(G);\n'
            '\\fill (E) circle (1pt) node[below left] {$E$};\n'
            '\\fill (F) circle (1pt) node[below right] {$F$};\n'
            '\\fill (G) circle (1pt) node[above right] {$G$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\node[below] at (6.1,0) {$a$};\n'
            '\\node[above left] at (6.1,1.1) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (cd, cr)
        
        noidungcauhoi = ('''Một hình chữ nhật $ABCD$ có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$. Một hình vuông $EFGH$ có chu vi bằng chu vi hình chữ nhật đó. Tính độ dài đường chéo $EG$ của hình vuông này (làm tròn kết quả với độ chính xác $0,05$).%s''' % (
            cd, cr, tikz_hinh
        ))
        
        loigiai = ('''Chu vi của hình chữ nhật $ABCD$ là:
$$2 \\cdot (%s + %s) = %s \\text{ (cm)}$$
Vì hình vuông $EFGH$ có chu vi bằng chu vi hình chữ nhật nên chu vi hình vuông bằng $%s\\text{ cm}$.\\
Độ dài cạnh $a$ của hình vuông $EFGH$ là:
$$a = %s : 4 = %s \\text{ (cm)}$$
Bình phương độ dài đường chéo $d = EG$ của hình vuông là:
$$d^2 = a^2 + a^2 = %s^2 + %s^2 = %s + %s = %s$$
Suy ra độ dài đường chéo của hình vuông là:
$$d = \\sqrt{%s} \\text{ (cm)}$$
Sử dụng máy tính cầm tay và làm tròn với độ chính xác $0,05$ (làm tròn đến hàng phần mười), ta được:
$$d \\approx %s \\text{ (cm)}$$
Vậy độ dài đường chéo của hình vuông khoảng $%s\\text{ cm}$.''' % (
            cd, cr, cv,
            cv,
            cv, canh_hv,
            canh_hv, canh_hv, canh_hv**2, canh_hv**2, duong_cheo_sq,
            duong_cheo_sq,
            dc_round,
            dc_round
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
