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

def bt_dang16_p1_b2_c4_hh6(self):
    ten = random.choice(['ABCD', 'MNPQ'])
    d1, d2, d3, d4 = ten[0], ten[1], ten[2], ten[3]
    dang = random.choice(['chu_vi', 'canh_ben', 'duong_cheo'])

    if dang == 'chu_vi':
        a = random.randint(4, 10)
        b = a + random.randint(4, 8)
        c = random.randint(4, 9)
        cv = a + b + 2 * c
        da = '$%s\\text{ cm}$' % (cv)
        pool = list(dict.fromkeys([v for v in [a + b + c, 2 * (a + b), cv + c, cv - 2] if v > 0 and v != cv]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình thang cân $%s$ có đáy nhỏ $%s%s = %s\\text{ cm}$, đáy lớn $%s%s = %s\\text{ cm}$ và cạnh bên $%s%s = %s\\text{ cm}$. Chu vi hình thang cân $%s$ bằng:' % (ten, d1, d2, a, d3, d4, b, d1, d4, c, ten))
        loigiai = (
            'Vì hai cạnh bên của hình thang cân bằng nhau nên $%s%s = %s%s = %s\\text{ cm}$.\\\\'
            'Chu vi hình thang cân $%s$ là: $%s + %s + %s + %s = %s\\text{ (cm)}$.' % (d2, d3, d1, d4, c, ten, a, b, c, c, cv)
        )
    elif dang == 'canh_ben':
        a = random.randint(4, 10)
        b = a + random.randint(2, 8)
        c = random.randint(3, 10)
        cv = a + b + 2 * c
        da = '$%s\\text{ cm}$' % (c)
        pool = list(dict.fromkeys([v for v in [2 * c, c + 2, c - 1, cv - a - b + 1] if v > 0 and v != c]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Một hình thang cân $%s$ có chu vi bằng $%s\\text{ cm}$, hai cạnh đáy dài $%s\\text{ cm}$ và $%s\\text{ cm}$. Độ dài mỗi cạnh bên của hình thang cân đó là:' % (ten, cv, a, b))
        loigiai = (
            'Tổng độ dài hai cạnh bên là: $%s - (%s + %s) = %s\\text{ (cm)}$.\\\\'
            'Vì hai cạnh bên của hình thang cân bằng nhau nên độ dài mỗi cạnh bên là: $%s : 2 = %s\\text{ (cm)}$.' % (cv, a, b, 2 * c, 2 * c, c)
        )
    else:
        d = random.randint(5, 18)
        da = '$%s\\text{ cm}$' % (d)
        pool = list(dict.fromkeys([v for v in [2 * d, d + 2, d - 2, d + 3] if v > 0 and v != d]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình thang cân $%s$ (hai đáy $%s%s$ và $%s%s$) có độ dài đường chéo $%s%s = %s\\text{ cm}$. Độ dài đường chéo $%s%s$ bằng:' % (ten, d1, d2, d3, d4, d1, d3, d, d2, d4))
        loigiai = ('Trong hình thang cân $%s$, hai đường chéo bằng nhau nên $%s%s = %s%s = %s\\text{ cm}$.' % (ten, d2, d4, d1, d3, d))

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
