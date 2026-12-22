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

def bt_dang11_p1_b1_c4_hh6(self):
    # Dạng 11: Tính chu vi hoặc độ dài cạnh của hình tam giác đều
    ten = random.choice(['ABC', 'MNP', 'DEF'])
    dang = random.choice(['tinh_cv', 'tinh_canh'])

    if dang == 'tinh_cv':
        kieu_so = random.choice(['nguyen', 'thap_phan'])
        if kieu_so == 'nguyen':
            a = random.randint(3, 18)
            a_str = str(a)
            p = 3 * a
            p_str = str(p)
            nhieu = list(dict.fromkeys([v for v in [2 * a, 4 * a, 6 * a, a + 3, p + 3] if v > 0 and v != p]))
            s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(nhieu, 3)]
        else:
            t = random.choice([15, 25, 35, 45, 55, 65])
            a_val = Fraction(t, 10)
            p_val = 3 * a_val
            a_str = ('%s,%s' % (t // 10, t % 10))
            p_int = int(p_val * 10)
            p_str = ('%s,%s' % (p_int // 10, p_int % 10)) if p_int % 10 != 0 else str(p_int // 10)
            nhieu = []
            for mult in [2, 4, 5, 6]:
                v = mult * a_val
                v_int = int(v * 10)
                vs = ('%s,%s' % (v_int // 10, v_int % 10)) if v_int % 10 != 0 else str(v_int // 10)
                if vs != p_str and vs not in nhieu:
                    nhieu.append(vs)
            s = ['$%s\\text{ cm}$' % str(x) for x in nhieu[:3]]
        da = '$%s\\text{ cm}$' % (p_str)
        noidungcauhoi = ('Cho tam giác đều $%s$ có độ dài một cạnh bằng $%s\\text{ cm}$. Chu vi của tam giác đều $%s$ là:' % (ten, a_str, ten))
        loigiai = (
            'Vì tam giác đều $%s$ có ba cạnh bằng nhau và cùng bằng $%s\\text{ cm}$ nên chu vi tam giác đều $%s$ là:\\\\'
            '$3 \\cdot %s = %s\\text{ (cm)}$.' % (ten, a_str, ten, a_str, p_str)
        )
    else:
        a = random.randint(4, 24)
        p = 3 * a
        da = '$%s\\text{ cm}$' % str(a)
        pool = list(dict.fromkeys([v for v in [a - 2, a + 2, p // 2 if p % 2 == 0 else a + 4, a + 3, 2 * a] if v > 0 and v != a]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = ('Một tam giác đều $%s$ có chu vi bằng $%s\\text{ cm}$. Độ dài mỗi cạnh của tam giác đều $%s$ là:' % (ten, p, ten))
        loigiai = (
            'Vì ba cạnh của tam giác đều $%s$ có độ dài bằng nhau nên độ dài mỗi cạnh là:\\\\'
            '$%s : 3 = %s\\text{ (cm)}$.' % (ten, p, a)
        )

    list_1 = ['\\True ' + da] + s
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
