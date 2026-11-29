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


def bt_dang17_p1_b1_c10_hh8(self):
    # Dạng 17: Vận dụng định lí Pythagore tìm trung đoạn rồi tính diện tích xung quanh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Bộ ba Pythagore (nua_day, d, b)
        bo_ba = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
        nua_day, d, b = random.choice(bo_ba)
        a = 2 * nua_day
        p = (3 * a) // 2
        sxq = p * d
        
        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (N) at (0,0);\n'
            '\\coordinate (P) at (4.8,0);\n'
            '\\coordinate (M) at (1.7,-1.4);\n'
            '\\coordinate (I) at ($(M)!0.5!(P)$);\n'
            '\\coordinate (S) at (2.1,3.3);\n'
            '\\draw[line width=1pt] (S)--(N) (S)--(M) (S)--(P) (N)--(M)--(P) (S)--(I);\n'
            '\\draw[line width=1pt, dashed] (N)--(P);\n'
            '\\fill (N) circle (1pt) node[left] {$N$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (P) circle (1pt) node[right] {$P$};\n'
            '\\fill (S) circle (1pt) node[above] {$S$};\n'
            '\\fill (I) circle (1pt) node[below right] {$I$};\n'
            '\\node[above right] at ($(S)!0.5!(P)$) {$%s\\text{ cm}$};\n'
            '\\node[below right] at ($(I)!0.5!(P)$) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (b, nua_day)
        
        noidungcauhoi = (
            'Tính diện tích xung quanh của hình chóp tam giác đều $S.MNP$ (như hình vẽ), biết $I$ là trung điểm của $MP$, $IP = %s\\text{ cm}$ và cạnh bên $SP = %s\\text{ cm}$.\\\n%s'
            % (nua_day, b, tikz_code)
        )
        
        da = '$%s\\text{ cm}^2$' % sxq
        s = [
            '$%s\\text{ cm}^2$' % (p * b),
            '$%s\\text{ cm}^2$' % (sxq // 2),
            '$%s\\text{ cm}^2$' % (a * d)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        
        da_d = ('\\True ' + str(da))
        list_1 = [da_d, str(das1), str(das2), str(das3)]
        random.shuffle(list_1)
        
        loigiai = (
            'Vì $S.MNP$ là hình chóp tam giác đều nên mặt bên $SMP$ là tam giác cân tại $S$.\\\n'
            'Do $I$ là trung điểm của $MP$ nên $SI$ vừa là đường trung tuyến vừa là đường cao của $\\Delta SMP$, hay $SI \\perp MP$ tại $I$.\\\n'
            'Áp dụng định lí Pythagore vào tam giác $SIP$ vuông tại $I$, ta có:\\\n'
            '$SI^2 + IP^2 = SP^2 \\Rightarrow SI^2 = %s^2 - %s^2 = %s - %s = %s \\Rightarrow SI = %s\\text{ (cm)}$.\\\n'
            'Độ dài cạnh đáy của hình chóp là: $MP = 2 \\cdot IP = 2 \\cdot %s = %s\\text{ (cm)}$.\\\n'
            'Nửa chu vi đáy của hình chóp là: $p = \\dfrac{1}{2}(%s + %s + %s) = %s\\text{ (cm)}$.\\\n'
            'Diện tích xung quanh của hình chóp tam giác đều $S.MNP$ là:\\\n'
            '$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'
            % (b, nua_day, b**2, nua_day**2, d**2, d, nua_day, a, a, a, a, p, p, d, sxq)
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
