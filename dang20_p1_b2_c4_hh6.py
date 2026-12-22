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

def bt_dang20_p1_b2_c4_hh6(self):
    dang = random.choice(['thoi_hcn', 'hbh_hcn'])

    if dang == 'thoi_hcn':
        c_thoi = random.randint(5, 16)
        cv = 4 * c_thoi
        nua_cv = 2 * c_thoi
        dai = c_thoi + random.randint(1, min(5, c_thoi - 2))
        rong = nua_cv - dai
        da = '$%s\\text{ cm}$' % (c_thoi)
        pool = list(dict.fromkeys([v for v in [dai, rong, nua_cv, c_thoi + 2] if v > 0 and v != c_thoi]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Một hình thoi có chu vi bằng chu vi của một hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$. Độ dài cạnh của hình thoi đó là:' % (dai, rong))
        loigiai = (
            'Chu vi hình chữ nhật là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\'
            'Vì chu vi hình thoi bằng $%s\\text{ cm}$ nên độ dài cạnh hình thoi là: $%s : 4 = %s\\text{ (cm)}$.' % (dai, rong, cv, cv, cv, c_thoi)
        )
    else:
        a = random.randint(6, 15)
        b = random.randint(3, a - 1)
        cv = 2 * (a + b)
        c1 = random.randint(4, a)
        c2 = a + b - c1
        while c2 <= 0 or c2 == c1:
            c1 = random.randint(4, a + b - 2)
            c2 = a + b - c1
        da = '$%s\\text{ cm}$' % (c2)
        pool = list(dict.fromkeys([v for v in [cv - c1, c1, c2 + 2, abs(a - b) + 1] if v > 0 and v != c2]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Một hình bình hành có độ dài hai cạnh kề nhau là $%s\\text{ cm}$ và $%s\\text{ cm}$. Một hình chữ nhật có cùng chu vi với hình bình hành đó và có một cạnh bằng $%s\\text{ cm}$. Độ dài cạnh kề còn lại của hình chữ nhật bằng:' % (a, b, c1))
        loigiai = (
            'Chu vi hình bình hành là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\'
            'Nửa chu vi hình chữ nhật là: $%s : 2 = %s\\text{ (cm)}$.\\\\'
            'Độ dài cạnh còn lại của hình chữ nhật là: $%s - %s = %s\\text{ (cm)}$.' % (a, b, cv, cv, a + b, a + b, c1, c2)
        )

    list_1 = ['\\True ' + str(da)] + s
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
