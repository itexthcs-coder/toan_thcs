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


def bt_dang20_p1_b2_c10_hh8(self):
    # Khai báo biến
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k = random.choice([2, 3, 4, 5])
        k2 = k * k
        noidungcauhoi = ('''Nếu giữ nguyên chiều cao của một hình chóp tứ giác đều và tăng độ dài cạnh đáy lên gấp $%s$ lần thì thể tích của hình chóp mới thay đổi như thế nào so với thể tích ban đầu?''' % (k))
        du = ['Tăng lên $%s$ lần' % k2]
        da = random.choice(du)
        s = [
            'Tăng lên $%s$ lần' % k,
            'Tăng lên $%s$ lần' % (2 * k),
            'Tăng lên $%s$ lần' % (k ** 3),
            'Không thay đổi'
        ]
        s = list(set([x for x in s if x != da]))
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        loigiai = ('''Gọi cạnh đáy và chiều cao ban đầu của hình chóp tứ giác đều lần lượt là $a$ và $h$.\\\\
Ta có bảng so sánh các đại lượng trước và sau khi thay đổi:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Trường hợp & Cạnh đáy & Chiều cao & Thể tích \\\\
\\hline
Ban đầu & $a$ & $h$ & $V = \\dfrac{1}{3}a^2 h$ \\\\
\\hline
Lúc sau & $%sa$ & $h$ & $V' = \\dfrac{1}{3}(%sa)^2 h = %s \\cdot \\left(\\dfrac{1}{3}a^2 h\\right) = %sV$ \\\\
\\hline
\\end{tabular}
\\end{center}
Vậy thể tích của hình chóp mới tăng lên $%s$ lần so với thể tích ban đầu.''' % (k, k, k2, k2, k2))
    else:
        k = random.choice([2, 3, 4, 5])
        noidungcauhoi = ('''Nếu giữ nguyên độ dài cạnh đáy của một hình chóp tứ giác đều và tăng chiều cao lên gấp $%s$ lần thì thể tích của hình chóp mới thay đổi như thế nào so với thể tích ban đầu?''' % (k))
        du = ['Tăng lên $%s$ lần' % k]
        da = random.choice(du)
        s = [
            'Tăng lên $%s$ lần' % (k * k),
            'Tăng lên $%s$ lần' % (3 * k),
            'Giảm đi $%s$ lần' % k,
            'Không thay đổi'
        ]
        s = list(set([x for x in s if x != da]))
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        loigiai = ('''Gọi cạnh đáy và chiều cao ban đầu của hình chóp tứ giác đều lần lượt là $a$ và $h$.\\\\
Ta có bảng so sánh các đại lượng trước và sau khi thay đổi:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Trường hợp & Cạnh đáy & Chiều cao & Thể tích \\\\
\\hline
Ban đầu & $a$ & $h$ & $V = \\dfrac{1}{3}a^2 h$ \\\\
\\hline
Lúc sau & $a$ & $%sh$ & $V' = \\dfrac{1}{3}a^2 (%sh) = %s \\cdot \\left(\\dfrac{1}{3}a^2 h\\right) = %sV$ \\\\
\\hline
\\end{tabular}
\\end{center}
Vậy thể tích của hình chóp mới tăng lên $%s$ lần so với thể tích ban đầu.''' % (k, k, k, k, k))

    da_d = ('\\True ' + str(da))
    da_s1 = str(das1)
    da_s2 = str(das2)
    da_s3 = str(das3)
    
    list_1 = [da_d, da_s1, da_s2, da_s3]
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
