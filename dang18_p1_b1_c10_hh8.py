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


def bt_dang18_p1_b1_c10_hh8(self):
    # Dạng 18: Vận dụng định lí Pythagore tính diện tích đáy rồi tính thể tích
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn cạnh đáy a chẵn chia hết cho 2, sao cho (a/2)*(h) chia hết cho 3 để làm tròn đẹp
        cases = [
            (6, 10, 27, '5,2'),
            (6, 8, 27, '5,2'),
            (12, 5, 108, '10,4'),
            (12, 7, 108, '10,4'),
            (6, 14, 27, '5,2')
        ]
        a, h, can_trong, str_can = random.choice(cases)
        nua_a = a // 2
        
        # Tính toán bằng Decimal chuẩn ROUND_HALF_UP
        val_can = Decimal(str_can.replace(',', '.'))
        val_s = Decimal(nua_a) * val_can
        val_v = (val_s * Decimal(h) / Decimal(3)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        
        str_v = str(val_v).replace('.', ',')
        str_v_sai1 = str((val_v * Decimal(3)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        str_v_sai2 = str((val_v * Decimal(2)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        str_v_sai3 = str((val_v + Decimal('10.0')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        
        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (B) at (1.8,-1.5);\n'
            '\\coordinate (H) at ($(A)!0.5!(B)$);\n'
            '\\coordinate (O) at ($(C)!0.6667!(H)$);\n'
            '\\coordinate (S) at ($(O)+(0,3.5)$);\n'
            '\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C);\n'
            '\\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (S)--(O);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (S) circle (1pt) node[above] {$S$};\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\node[right] at ($(S)!0.5!(O)$) {$%s\\text{ cm}$};\n'
            '\\node[below right] at ($(B)!0.5!(C)$) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (h, a)
        
        noidungcauhoi = (
            'Tính thể tích hình chóp tam giác đều $S.ABC$ (như hình vẽ), biết cạnh đáy bằng $%s\\text{ cm}$, chiều cao của hình chóp $SO = %s\\text{ cm}$. Cho biết $\\sqrt{%s} \\approx %s$.\\\n%s'
            % (a, h, can_trong, str_can, tikz_code)
        )
        
        da = '$%s\\text{ cm}^3$' % str_v
        s = [
            '$%s\\text{ cm}^3$' % str_v_sai1,
            '$%s\\text{ cm}^3$' % str_v_sai2,
            '$%s\\text{ cm}^3$' % str_v_sai3
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        
        da_d = ('\\True ' + str(da))
        list_1 = [da_d, str(das1), str(das2), str(das3)]
        random.shuffle(list_1)
        
        loigiai = (
            'Trong tam giác đều $ABC$ kẻ đường cao $CH \\perp AB$ ($H \\in AB$), suy ra $CH$ đồng thời là đường trung tuyến của $\\Delta ABC$.\\\n'
            'Do đó $BH = HA = \\dfrac{1}{2} AB = %s\\text{ (cm)}$.\\\n'
            'Áp dụng định lí Pythagore vào tam giác $AHC$ vuông tại $H$, ta có:\\\n'
            '$HA^2 + HC^2 = AC^2 \\Rightarrow %s^2 + HC^2 = %s^2 \\Rightarrow HC^2 = %s - %s = %s \\Rightarrow HC = \\sqrt{%s}\\text{ (cm)}$.\\\n'
            'Diện tích tam giác đáy $ABC$ là:\\\n'
            '$S = \\dfrac{1}{2} AB \\cdot CH = \\dfrac{1}{2} \\cdot %s \\cdot \\sqrt{%s} = %s\\sqrt{%s}\\text{ (cm}^2\\text{)}$.\\\n'
            'Thể tích của hình chóp tam giác đều $S.ABC$ là:\\\n'
            '$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s\\sqrt{%s} \\cdot %s \\approx %s\\text{ (cm}^3\\text{)}$.'
            % (nua_a, nua_a, a, a**2, nua_a**2, can_trong, can_trong, a, can_trong, nua_a, can_trong, nua_a, can_trong, h, str_v)
        )
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
