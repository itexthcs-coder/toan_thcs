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

def bt_dang16_p1_b1_c4_hh6(self):
    # Dạng 16: Tính độ dài đường chéo chính của hình lục giác đều khi biết cạnh và ngược lại
    dang = random.choice(['canh_sang_dcc', 'dcc_sang_canh', 'tong_3_dcc'])
    a = random.randint(2, 12)
    d = 2 * a

    if dang == 'canh_sang_dcc':
        da = '$%s\\text{ cm}$' % str(d)
        pool = list(dict.fromkeys([v for v in [a, 3 * a, 4 * a, 6 * a, d + 2] if v > 0 and v != d]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình lục giác đều $ABCDEF$ có cạnh $AB = %s\\text{ cm}$. Độ dài đường chéo chính $AD$ là:' % (a))
        loigiai = (
            'Hình lục giác đều $ABCDEF$ được ghép bởi $6$ tam giác đều cạnh $%s\\text{ cm}$ chung đỉnh $O$ nên $OA = OD = AB = %s\\text{ cm}$.\\\\'
            'Độ dài đường chéo chính $AD = OA + OD = %s + %s = %s\\text{ (cm)}$.' % (a, a, a, a, d)
        )
    elif dang == 'dcc_sang_canh':
        da = '$%s\\text{ cm}$' % str(a)
        pool = list(dict.fromkeys([v for v in [d, d + a, 6 * a, a + 2, a - 1, a + 3] if v > 0 and v != a]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình lục giác đều $ABCDEF$ có đường chéo chính $BE = %s\\text{ cm}$. Độ dài cạnh $BC$ bằng:' % (d))
        loigiai = (
            'Mỗi đường chéo chính của hình lục giác đều có độ dài gấp đôi độ dài cạnh của nó.\\\\'
            'Vậy độ dài cạnh $BC$ là: $%s : 2 = %s\\text{ (cm)}$.' % (d, a)
        )
    else:
        tong = 3 * d
        da = '$%s\\text{ cm}$' % str(tong)
        pool = list(dict.fromkeys([v for v in [d, 3 * a, 2 * d, tong + 6, tong - 3] if v > 0 and v != tong]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình lục giác đều $ABCDEF$ có cạnh bằng $%s\\text{ cm}$. Tổng độ dài ba đường chéo chính $AD + BE + CF$ bằng:' % (a))
        loigiai = (
            'Mỗi đường chéo chính của hình lục giác đều dài gấp đôi cạnh nên $AD = BE = CF = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Tổng độ dài ba đường chéo chính là: $%s + %s + %s = %s\\text{ (cm)}$.' % (a, d, d, d, d, tong)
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
