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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang5_p3_b2_c4_hh7(self):
    # Dạng 5: Tỉ lệ độ dài ba cạnh của hai tam giác bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ti_le = [(3, 4, 5), (4, 5, 6), (3, 5, 7), (5, 7, 8)]
        p1, p2, p3 = random.choice(bo_ti_le)
        k = random.choice([1.5, 2, 2.5, 3, 3.5])
        hieu = (p2 - p1) * k
        chu_vi = (p1 + p2 + p3) * k

        def fmt(val):
            return str(int(val)) if val == int(val) else str(val).replace('.', ',')

        hieu_str = fmt(hieu)
        k_str = fmt(k)
        cv_str = fmt(chu_vi)
        ab_str = fmt(p1 * k)
        bc_str = fmt(p2 * k)
        ac_str = fmt(p3 * k)

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Cạnh của $\\Delta ABC$ & $AB$ & $BC$ & $AC$ \\\\ \\hline\n'
            'Hệ số tỉ lệ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Cạnh tương ứng của $\\Delta MNP$ & $MN$ & $NP$ & $MP$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (p1, p2, p3)

        noidungcauhoi = (
            'Cho $\\Delta ABC = \\Delta MNP$ có tỉ lệ các cạnh cho trong bảng sau và biết $NP - MN = %s\\text{ cm}$. '
            'Chu vi của $\\Delta MNP$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % (hieu_str, bang_minh_hoa)
        )

        dapan = '\\shortans[0]{$%s$}\n' % cv_str

        loigiai = (
            'Vì $\\Delta ABC = \\Delta MNP$ nên $MN = AB$, $NP = BC$, $MP = AC$.\\\\*\n'
            'Do đó $NP - MN = BC - AB = %s\\text{ cm}$.\\\\*\n'
            'Vì độ dài các cạnh $AB, BC, AC$ lần lượt tỉ lệ với $%s; %s; %s$ nên ta có:\\\\*\n'
            '$\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{AC}{%s}$.\\\\*\n'
            'Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\*\n'
            '$\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{AC}{%s} = \\dfrac{BC - AB}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\*\n'
            'Suy ra $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $AC = %s\\text{ cm}$.\\\\*\n'
            'Vậy chu vi của $\\Delta MNP$ bằng chu vi của $\\Delta ABC$ và bằng: $%s + %s + %s = %s\\text{ (cm)}$.'
            % (hieu_str, p1, p2, p3, p1, p2, p3, p1, p2, p3, p2, p1, hieu_str, p2 - p1, k_str,
               ab_str, bc_str, ac_str, ab_str, bc_str, ac_str, cv_str)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
