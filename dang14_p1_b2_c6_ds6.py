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

def bt_dang14_p1_b2_c6_ds6(self):
    # Dạng 14: So sánh hai phân số không cùng mẫu (bao gồm phân số âm và mẫu âm)
    pairs = [(4, 6), (6, 8), (6, 9), (8, 12), (9, 12), (10, 15), (12, 18)]
    b1, b2 = random.choice(pairs)
    a1 = random.choice([-7, -5, -3, -1, 1, 5, 7])
    while math.gcd(abs(a1), b1) != 1:
        a1 = -1
    a2 = random.choice([-11, -7, -5, -1, 1, 5, 7, 11])
    while math.gcd(abs(a2), b2) != 1 or Fraction(a1, b1) == Fraction(a2, b2):
        a2 = 1 if Fraction(a1, b1) != Fraction(1, b2) else -1

    # Cho a1/b1 co mau duong hoac am ngau nhien
    f1 = Fraction(a1, b1)
    f2 = Fraction(a2, b2)
    sign_right = '<' if f1 < f2 else '>'
    sign_wrong = '>' if f1 < f2 else '<'

    use_neg_den = random.choice([True, False])
    if use_neg_den:
        disp1 = '\\dfrac{%s}{-%s}' % (-a1, b1)
        step_d = 'Đưa về mẫu dương: $%s = \\dfrac{%s}{%s}$. ' % (disp1, a1, b1)
    else:
        disp1 = '\\dfrac{%s}{%s}' % (a1, b1)
        step_d = ''
    disp2 = '\\dfrac{%s}{%s}' % (a2, b2)

    mc = math.lcm(b1, b2)
    t1_mc = a1 * (mc // b1)
    t2_mc = a2 * (mc // b2)

    da = '$%s %s %s$' % (disp1, sign_right, disp2)
    s1 = '$%s %s %s$' % (disp1, sign_wrong, disp2)
    s2 = '$%s = %s$' % (disp1, disp2)
    s3 = 'Không thể so sánh vì hai phân số khác mẫu'

    noidungcauhoi = ('So sánh hai phân số $%s$ và $%s$ ta được' % (disp1, disp2))
    list_1 = ['\\True ' + da, s1, s2, s3]
    random.shuffle(list_1)

    loigiai = ('%sQuy đồng mẫu chung $%s$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $%s = \\dfrac{%s}{%s}$.\\\\Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$, suy ra $%s %s %s$.' % (step_d, mc, a1, b1, t1_mc, mc, disp2, t2_mc, mc, t1_mc, sign_right, t2_mc, t1_mc, mc, sign_right, t2_mc, mc, disp1, sign_right, disp2))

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
