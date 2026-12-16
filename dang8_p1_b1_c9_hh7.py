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


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def pick_distinct_wrongs(true_str, cand_list):
    seen = {true_str}
    wrongs = []
    for c in cand_list:
        if c not in seen:
            seen.add(c)
            wrongs.append(c)
        if len(wrongs) == 3:
            break
    return wrongs

def bt_dang8_p1_b1_c9_hh7(self):
    # Dạng 8: Nhận biết khẳng định đúng về góc lớn nhất / cạnh huyền trong tam giác vuông hoặc tù
    mode = random.choice(['right', 'obtuse'])
    tri = random.choice([('A', 'B', 'C'), ('M', 'N', 'P')])
    v1, v2, v3 = tri
    if mode == 'right':
        da = 'Trong $\\Delta %s%s%s$ vuông tại $%s$, cạnh huyền $%s%s$ là cạnh lớn nhất' % (v1, v2, v3, v1, v2, v3)
        wrongs = [
            'Trong $\\Delta %s%s%s$ vuông tại $%s$, cạnh góc vuông $%s%s$ có thể lớn hơn cạnh huyền $%s%s$' % (v1, v2, v3, v1, v1, v2, v2, v3),
            'Trong $\\Delta %s%s%s$ vuông tại $%s$, góc $%s$ là góc nhọn lớn hơn góc $%s$' % (v1, v2, v3, v1, v2, v1),
            'Trong $\\Delta %s%s%s$ vuông tại $%s$, hai cạnh góc vuông luôn có độ dài bằng nhau' % (v1, v2, v3, v1),
        ]
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$. Khẳng định nào sau đây luôn đúng?' % (v1, v2, v3, v1))
        loigiai = ('Trong tam giác vuông, góc vuông là góc lớn nhất nên cạnh đối diện với góc vuông (cạnh huyền $%s%s$) luôn là cạnh lớn nhất.' % (v2, v3))
    else:
        da = 'Trong $\\Delta %s%s%s$ tù tại $%s$, cạnh đối diện với góc $%s$ là cạnh $%s%s$ lớn nhất' % (v1, v2, v3, v1, v1, v2, v3)
        wrongs = [
            'Trong $\\Delta %s%s%s$ tù tại $%s$, cạnh $%s%s$ lớn hơn cạnh $%s%s$' % (v1, v2, v3, v1, v1, v2, v2, v3),
            'Trong $\\Delta %s%s%s$ tù tại $%s$, góc $%s$ có thể là góc tù thứ hai' % (v1, v2, v3, v1, v2),
            'Trong $\\Delta %s%s%s$ tù tại $%s$, cạnh đối diện với góc tù là cạnh nhỏ nhất' % (v1, v2, v3, v1),
        ]
        noidungcauhoi = ('Cho $\\Delta %s%s%s$ có $\\widehat{%s}$ là góc tù. Khẳng định nào sau đây đúng?' % (v1, v2, v3, v1))
        loigiai = ('Trong tam giác tù, góc tù là góc lớn nhất nên cạnh đối diện với góc tù (cạnh $%s%s$) là cạnh lớn nhất.' % (v2, v3))
    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)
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
