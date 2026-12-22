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

def bt_dang12_p1_b1_c4_hh6(self):
    # Dạng 12: Tính biểu thức độ dài các cạnh hoặc tổng hai góc trong tam giác đều
    ten = random.choice(['ABC', 'MNP', 'DEF', 'HKL'])
    d1, d2, d3 = ten[0], ten[1], ten[2]
    dang = random.choice(['tong_2_canh', 'tong_2_goc'])

    if dang == 'tong_2_canh':
        a = random.randint(3, 15)
        k1 = random.choice([1, 2])
        k2 = random.choice([1, 2, 3])
        ans = (k1 + k2) * a
        da = '$%s\\text{ cm}$' % str(ans)
        pool = list(dict.fromkeys([v for v in [a, 2 * a, 3 * a, 4 * a, 5 * a, 6 * a, ans + 2, ans - 2] if v > 0 and v != ans]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        t1 = ('%s%s' % (d2, d3)) if k1 == 1 else ('%s \\cdot %s%s' % (k1, d2, d3))
        t2 = ('%s%s' % (d3, d1)) if k2 == 1 else ('%s \\cdot %s%s' % (k2, d3, d1))
        noidungcauhoi = ('Cho tam giác đều $%s$ có cạnh $%s%s = %s\\text{ cm}$. Giá trị của $%s + %s$ bằng:' % (ten, d1, d2, a, t1, t2))
        loigiai = (
            'Vì $%s$ là tam giác đều nên $%s%s = %s%s = %s%s = %s\\text{ cm}$.\\\\'
            'Do đó $%s + %s = %s \\cdot %s + %s \\cdot %s = %s\\text{ cm}$.'
            % (ten, d1, d2, d2, d3, d3, d1, a, t1, t2, k1, a, k2, a, ans)
        )
    else:
        a = random.randint(4, 12)
        da = '$120^\\circ$'
        s = random.sample(['$60^\\circ$', '$90^\\circ$', '$180^\\circ$', '$150^\\circ$'], 3)
        noidungcauhoi = (
            'Cho tam giác đều $%s$ có cạnh $%s%s = %s\\text{ cm}$. Tổng số đo hai góc $\\widehat{%s} + \\widehat{%s}$ bằng:'
            % (ten, d1, d2, a, d2, d3)
        )
        loigiai = (
            'Trong tam giác đều $%s$, mỗi góc bằng $60^\\circ$ nên $\\widehat{%s} = \\widehat{%s} = 60^\\circ$.\\\\'
            'Vậy $\\widehat{%s} + \\widehat{%s} = 60^\\circ + 60^\\circ = 120^\\circ$.' % (ten, d2, d3, d2, d3)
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
