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

def bt_dang17_p1_b3_c4_hh7(self):
    # Dạng 17: Kết hợp tính chất góc kề bù để chứng minh tam giác bằng nhau (c.g.c)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo = [('A', 'B', 'C', 'D', 'E'), ('M', 'N', 'P', 'H', 'K')]
        A, B, C, D, E = random.choice(bo)
        
        hinh_ve = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\coordinate (A) at (0,2.2);'
            '\\coordinate (B) at (-1.2,0);'
            '\\coordinate (C) at (1.2,0);'
            '\\coordinate (D) at (-2.4,0);'
            '\\coordinate (E) at (2.4,0);'
            '\\draw[line width=1pt] (D)--(E) (A)--(B) (A)--(C) (A)--(D) (A)--(E);'
            '\\fill (A) circle (1pt) node[above] {$%s$};'
            '\\fill (B) circle (1pt) node[below] {$%s$};'
            '\\fill (C) circle (1pt) node[below] {$%s$};'
            '\\fill (D) circle (1pt) node[below] {$%s$};'
            '\\fill (E) circle (1pt) node[below] {$%s$};'
            '\\end{tikzpicture}'
            '\\end{center}'
        ) % (A, B, C, D, E)

        da_dung = 'Cả $\\triangle %s%s%s = \\triangle %s%s%s$ và $\\triangle %s%s%s = \\triangle %s%s%s$ đều đúng' % (A, B, D, A, C, E, A, B, E, A, C, D)
        s = [
            'Chỉ có $\\triangle %s%s%s = \\triangle %s%s%s$' % (A, B, D, A, C, E),
            'Chỉ có $\\triangle %s%s%s = \\triangle %s%s%s$' % (A, B, D, A, E, C),
            'Chỉ có $\\triangle %s%s%s = \\triangle %s%s%s$' % (A, B, E, A, C, D)
        ]
        
        du = [da_dung]
        da = random.choice(du)
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            'Cho $\\triangle %s%s%s$ có $%s%s = %s%s$. Lấy điểm $%s$ trên tia đối của tia $%s%s$ và điểm $%s$ trên tia đối của tia $%s%s$ sao cho $%s%s = %s%s$. Biết $\\widehat{%s%s%s} = \\widehat{%s%s%s}$, cặp tam giác nào sau đây bằng nhau theo trường hợp cạnh - góc - cạnh (c.g.c)?%s'
            % (A, B, C, A, B, A, C, D, B, C, E, C, B, B, D, C, E, A, B, C, A, C, B, hinh_ve)
        )
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            'Ta có $\\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ$ (hai góc kề bù) và $\\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ$ (hai góc kề bù).\\'
            'Mà $\\widehat{%s%s%s} = \\widehat{%s%s%s}$ nên $\\widehat{%s%s%s} = \\widehat{%s%s%s}$.\\'
            'Xét $\\triangle %s%s%s$ và $\\triangle %s%s%s$ có: $%s%s = %s%s$, $\\widehat{%s%s%s} = \\widehat{%s%s%s}$, $%s%s = %s%s$. Suy ra $\\triangle %s%s%s = \\triangle %s%s%s$ (c.g.c).\\'
            'Mặt khác, $%s%s = %s%s + %s%s = %s%s + %s%s = %s%s$, nên xét $\\triangle %s%s%s$ và $\\triangle %s%s%s$ có: $%s%s = %s%s$, $\\widehat{%s%s%s} = \\widehat{%s%s%s}$, $%s%s = %s%s$. Suy ra $\\triangle %s%s%s = \\triangle %s%s%s$ (c.g.c).'
            % (A, B, C, A, B, D, A, C, B, A, C, E, A, B, C, A, C, B, A, B, D, A, C, E,
               A, B, D, A, C, E, A, B, A, C, A, B, D, A, C, E, B, D, C, E, A, B, D, A, C, E,
               B, E, B, C, C, E, C, B, B, D, C, D, A, B, E, A, C, D, A, B, A, C, A, B, C, A, C, B, B, E, C, D, A, B, E, A, C, D)
        )

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \\n' +
               '\\begin{ex}\\n' +
               str(noidungcauhoi) + '\\n\\choice \\n' +
               '{' + str(list_1[1]) + '}\\n' +
               '{' + str(list_1[2]) + '}\\n' +
               '{' + str(list_1[3]) + '}\\n' +
               '{' + str(list_1[0]) + '}\\n' +
               '\\loigiai{' + str(loigiai) + '}\\n' +
               '\\end{ex}\\n \\end{minipage} \\n\\n')
    return content
