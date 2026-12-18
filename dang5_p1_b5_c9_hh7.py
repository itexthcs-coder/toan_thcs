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
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang5_p1_b5_c9_hh7(self):
    case = random.choice(['nhon', 'vuong', 'tu'])
    if case == 'nhon':
        noidungcauhoi = '''Cho $\\Delta ABC$ là tam giác nhọn có trực tâm $H$. Vị trí của điểm $H$ so với $\\Delta ABC$ là'''
        da = 'nằm bên trong $\\Delta ABC$'
        s = ['nằm bên ngoài $\\Delta ABC$', 'trùng với một đỉnh của $\\Delta ABC$', 'nằm trên trung điểm của một cạnh']
        loigiai = '''Theo nhận xét về vị trí trực tâm, khi $\\Delta ABC$ là tam giác nhọn thì trực tâm $H$ nằm bên trong tam giác.'''
    elif case == 'vuong':
        dinh = random.choice(['A', 'B', 'C'])
        khac = [x for x in ['A', 'B', 'C'] if x != dinh]
        noidungcauhoi = '''Cho $\\Delta ABC$ vuông tại đỉnh $%s$ có trực tâm $H$. Khi đó trực tâm $H$''' % dinh
        da = 'trùng với đỉnh $%s$' % dinh
        s = [
            'trùng với trung điểm cạnh $%s%s$' % (khac[0], khac[1]),
            'nằm hoàn toàn bên trong $\\Delta ABC$',
            'nằm bên ngoài $\\Delta ABC$'
        ]
        loigiai = '''Khi $\\Delta ABC$ vuông tại $%s$ thì hai cạnh góc vuông $%s%s$ và $%s%s$ chính là hai đường cao cắt nhau tại $%s$, do đó trực tâm $H$ trùng với đỉnh $%s$.''' % (dinh, dinh, khac[0], dinh, khac[1], dinh, dinh)
    else:
        noidungcauhoi = '''Cho $\\Delta ABC$ là tam giác tù có trực tâm $H$. Vị trí của điểm $H$ so với $\\Delta ABC$ là'''
        da = 'nằm bên ngoài $\\Delta ABC$'
        s = ['nằm bên trong $\\Delta ABC$', 'trùng với một đỉnh của $\\Delta ABC$', 'nằm trên cạnh lớn nhất của $\\Delta ABC$']
        loigiai = '''Khi $\\Delta ABC$ là tam giác tù thì trực tâm $H$ nằm bên ngoài tam giác.'''
    random.shuffle(s)
    opts = ['\\True ' + da] + s
    random.shuffle(opts)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(opts[0]) + '}\n' +
        '{' + str(opts[1]) + '}\n' +
        '{' + str(opts[2]) + '}\n' +
        '{' + str(opts[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
