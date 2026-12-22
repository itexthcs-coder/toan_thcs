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

def bt_dang20_p1_b1_c4_hh6(self):
    # Dạng 20: So sánh chu vi hoặc độ dài cạnh giữa tam giác đều, hình vuông và hình lục giác đều
    dang = random.choice(['cung_cv_tgd_hv', 'cung_cv_hv_lgd', 'cung_canh_tong_cv'])

    if dang == 'cung_cv_tgd_hv':
        k = random.randint(2, 6)
        p = 12 * k
        c_tgd = p // 3
        c_hv = p // 4
        hieu = c_tgd - c_hv
        da = '$%s\\text{ cm}$' % str(hieu)
        pool = list(dict.fromkeys([v for v in [c_tgd, c_hv, hieu + 1, hieu + 2, 2 * hieu, hieu + 3] if v > 0 and v != hieu]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = (
            'Một hình tam giác đều và một hình vuông có cùng chu vi bằng $%s\\text{ cm}$. Cạnh của hình tam giác đều dài hơn cạnh của hình vuông bao nhiêu xăng-ti-mét?'
            % (p)
        )
        loigiai = (
            'Độ dài cạnh hình tam giác đều là: $%s : 3 = %s\\text{ (cm)}$.\\\\'
            'Độ dài cạnh hình vuông là: $%s : 4 = %s\\text{ (cm)}$.\\\\'
            'Cạnh hình tam giác đều dài hơn cạnh hình vuông là: $%s - %s = %s\\text{ (cm)}$.'
            % (p, c_tgd, p, c_hv, c_tgd, c_hv, hieu)
        )
    elif dang == 'cung_cv_hv_lgd':
        k = random.randint(2, 6)
        p = 12 * k
        c_hv = p // 4
        c_lg = p // 6
        hieu = c_hv - c_lg
        da = '$%s\\text{ cm}$' % str(hieu)
        pool = list(dict.fromkeys([v for v in [c_hv, c_lg, hieu + 1, hieu + 3, 2 * hieu, hieu + 4] if v > 0 and v != hieu]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = (
            'Một hình vuông và một hình lục giác đều có cùng chu vi bằng $%s\\text{ cm}$. Cạnh của hình vuông dài hơn cạnh của hình lục giác đều bao nhiêu xăng-ti-mét?'
            % (p)
        )
        loigiai = (
            'Độ dài cạnh hình vuông là: $%s : 4 = %s\\text{ (cm)}$.\\\\'
            'Độ dài cạnh hình lục giác đều là: $%s : 6 = %s\\text{ (cm)}$.\\\\'
            'Cạnh hình vuông dài hơn cạnh hình lục giác đều là: $%s - %s = %s\\text{ (cm)}$.'
            % (p, c_hv, p, c_lg, c_hv, c_lg, hieu)
        )
    else:
        a = random.randint(2, 10)
        tong = (3 + 4 + 6) * a
        da = '$%s\\text{ cm}$' % str(tong)
        pool = list(dict.fromkeys([v for v in [10 * a, 12 * a, 14 * a, 15 * a, tong + a] if v > 0 and v != tong]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = (
            'Cho một hình tam giác đều, một hình vuông và một hình lục giác đều đều có cạnh bằng $%s\\text{ cm}$. Tổng chu vi của cả ba hình đó bằng:'
            % (a)
        )
        loigiai = (
            'Chu vi hình tam giác đều là: $3 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Chu vi hình vuông là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Chu vi hình lục giác đều là: $6 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Tổng chu vi của cả ba hình là: $%s + %s + %s = %s\\text{ (cm)}$.'
            % (a, 3 * a, a, 4 * a, a, 6 * a, 3 * a, 4 * a, 6 * a, tong)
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
