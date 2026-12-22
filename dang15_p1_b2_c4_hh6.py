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

def bt_dang15_p1_b2_c4_hh6(self):
    ten = random.choice(['ABCD', 'MNPQ'])
    d1, d2, d3, d4 = ten[0], ten[1], ten[2], ten[3]
    dang = random.choice(['duong_cheo', 'chu_vi'])

    if dang == 'duong_cheo':
        m = random.randint(3, 12)
        n = random.randint(2, 10)
        while m == n:
            n = random.randint(2, 10)
        ans = m + n
        da = '$%s\\text{ cm}$' % (ans)
        pool = list(dict.fromkeys([v for v in [2 * m, 2 * n, 2 * (m + n), abs(m - n), ans + 2] if v > 0 and v != ans]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình bình hành $%s$ có hai đường chéo $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ cắt nhau tại $O$. Tổng độ dài $O%s + O%s$ bằng:' % (ten, d1, d3, 2 * m, d2, d4, 2 * n, d1, d2))
        loigiai = (
            'Trong hình bình hành $%s$, hai đường chéo cắt nhau tại trung điểm $O$ của mỗi đường nên:\\\\'
            '$O%s = %s : 2 = %s\\text{ (cm)}$ và $O%s = %s : 2 = %s\\text{ (cm)}$.\\\\'
            'Vậy $O%s + O%s = %s + %s = %s\\text{ (cm)}$.' % (ten, d1, 2 * m, m, d2, 2 * n, n, d1, d2, m, n, ans)
        )
    else:
        a = random.randint(6, 15)
        b = random.randint(3, a - 1)
        cv = 2 * (a + b)
        da = '$%s\\text{ cm}$' % (cv)
        pool = list(dict.fromkeys([v for v in [a + b, 4 * a, 4 * b, cv + 2] if v > 0 and v != cv]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình bình hành $%s$ có độ dài hai cạnh $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. Chu vi hình bình hành $%s$ là:' % (ten, d1, d2, a, d2, d3, b, ten))
        loigiai = (
            'Trong hình bình hành $%s$, các cạnh đối bằng nhau nên $%s%s = %s%s = %s\\text{ cm}$ và $%s%s = %s%s = %s\\text{ cm}$.\\\\'
            'Chu vi hình bình hành $%s$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (ten, d3, d4, d1, d2, a, d4, d1, d2, d3, b, ten, a, b, cv)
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
