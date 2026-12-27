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

def bt_dang6_p1_b2_c6_ds6(self):
    # Dạng 6: So sánh một phân số âm và một phân số dương qua số 0 (không cần quy đồng)
    a1 = random.choice([-19, -15, -13, -11, -7])
    b1 = random.choice([37, 43, 59, 81, 97])
    a2 = random.choice([5, 7, 11, 13])
    b2 = random.choice([41, 67, 89, 93])
    # Doi khi cho mau am cho phan so thu nhat hoac thu hai (nhung van dam bao 1 am, 1 duong)
    neg_first = random.choice([True, False])
    if neg_first:
        f_neg = '\\dfrac{%s}{%s}' % (a1, b1)
        f_pos = '\\dfrac{%s}{%s}' % (a2, b2)
        da = '$%s < %s$' % (f_neg, f_pos)
        s1 = '$%s > %s$' % (f_neg, f_pos)
        s2 = '$%s = %s$' % (f_neg, f_pos)
        s3 = 'Không so sánh được nếu chưa quy đồng mẫu số'
        q_pair = '%s$ và $%s' % (f_neg, f_pos)
        explain = 'Vì $%s < 0$ (tử âm, mẫu dương) và $0 < %s$ (tử dương, mẫu dương) nên $%s < %s$.' % (f_neg, f_pos, f_neg, f_pos)
    else:
        f_pos = '\\dfrac{%s}{%s}' % (a2, b2)
        f_neg = '\\dfrac{%s}{%s}' % (-a1, -b1) if random.choice([True, False]) else '\\dfrac{%s}{%s}' % (a1, b1)
        # Wait: -a1 / -b1 la DUONG! Chu y dau!
        f_neg = '\\dfrac{%s}{-%s}' % (-a1, b1)  # tu duong, mau am -> AM!
        da = '$%s > %s$' % (f_pos, f_neg)
        s1 = '$%s < %s$' % (f_pos, f_neg)
        s2 = '$%s = %s$' % (f_pos, f_neg)
        s3 = 'Không so sánh được vì mẫu số $%s < 0$' % (-b1)
        q_pair = '%s$ và $%s' % (f_pos, f_neg)
        explain = 'Vì $%s > 0$ và $%s = \\dfrac{%s}{%s} < 0$ nên $%s > %s$.' % (f_pos, f_neg, a1, b1, f_pos, f_neg)

    noidungcauhoi = ('Không cần quy đồng mẫu số, so sánh hai phân số $%s$ ta được' % (q_pair))
    list_1 = ['\\True ' + da, s1, s2, s3]
    random.shuffle(list_1)
    loigiai = explain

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
