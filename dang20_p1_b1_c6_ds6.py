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

def bt_dang20_p1_b1_c6_ds6(self):
    # Dạng 20: Đổi số đo thời gian (phút sang giờ) hoặc độ dài (cm sang m) dưới dạng phân số tối giản
    mode = random.choice(['time', 'length'])
    if mode == 'time':
        mins = random.choice([10, 12, 15, 20, 24, 30, 36, 40, 45, 75, 80, 90, 105])
        fr = Fraction(mins, 60)
        p, q = fr.numerator, fr.denominator
        da = '$\\dfrac{%s}{%s}$ giờ' % (p, q)
        cand = [
            '$\\dfrac{%s}{%s}$ giờ' % (q, p),
            '$\\dfrac{%s}{%s}$ giờ' % (p + 1, q),
            '$\\dfrac{%s}{%s}$ giờ' % (p, q + 1),
            '$\\dfrac{%s}{100}$ giờ' % (mins)
        ]
        noidungcauhoi = ('Viết số đo thời gian $%s$ phút theo đơn vị giờ dưới dạng phân số tối giản ta được' % (mins))
        gcd_val = math.gcd(mins, 60)
        loigiai = ('Vì $1$ giờ $= 60$ phút nên $%s$ phút $= \\dfrac{%s}{60}$ giờ.\\\\Chia cả tử số và mẫu số cho ước chung lớn nhất là $%s$, ta được $\\dfrac{%s : %s}{60 : %s} = \\dfrac{%s}{%s}$ giờ.' % (mins, mins, gcd_val, mins, gcd_val, gcd_val, p, q))
    else:
        cms = random.choice([15, 20, 25, 35, 40, 45, 60, 75, 80, 120, 125])
        fr = Fraction(cms, 100)
        p, q = fr.numerator, fr.denominator
        da = '$\\dfrac{%s}{%s}$ mét' % (p, q)
        cand = [
            '$\\dfrac{%s}{%s}$ mét' % (q, p),
            '$\\dfrac{%s}{%s}$ mét' % (p + 1, q),
            '$\\dfrac{%s}{%s}$ mét' % (p, q + 1),
            '$\\dfrac{%s}{60}$ mét' % (cms)
        ]
        noidungcauhoi = ('Viết số đo độ dài $%s\\text{ cm}$ theo đơn vị mét dưới dạng phân số tối giản ta được' % (cms))
        gcd_val = math.gcd(cms, 100)
        loigiai = ('Vì $1\\text{ m} = 100\\text{ cm}$ nên $%s\\text{ cm} = \\dfrac{%s}{100}\\text{ m}$.\\\\Chia cả tử số và mẫu số cho ước chung lớn nhất là $%s$, ta được $\\dfrac{%s : %s}{100 : %s} = \\dfrac{%s}{%s}$ mét.' % (cms, cms, gcd_val, cms, gcd_val, gcd_val, p, q))

    distractors = []
    for c in cand:
        if c != da and c not in distractors:
            distractors.append(c)
        if len(distractors) == 3:
            break

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
