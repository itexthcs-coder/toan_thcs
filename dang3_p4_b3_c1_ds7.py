# -*- coding: utf-8 -*-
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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang3_p4_b3_c1_ds7(self):
    # Dạng 3: Rút gọn biểu thức phân số chứa nhiều lũy thừa khác cơ số
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        b = random.choice([4, 5, 6])
        c = 2 * b - random.choice([1, 2])
        k3 = 2 * b - c
        d = random.choice([1, 2])
        if (c + 3 * d + k3) % 2 != 0:
            d += 1
        a = (c + 3 * d + k3) // 2
        exp_2_tu = 2 * a
        exp_3_tu = 2 * b
        exp_2_mau = c + 3 * d
        
        noidungcauhoi = ("""Rút gọn biểu thức sau về dạng một lũy thừa:\\\\
$$C = \\dfrac{4^{%s} \\cdot 9^{%s}}{6^{%s} \\cdot 8^{%s}}$$""" % (a, b, c, d))
        
        loigiai = ("""Ta phân tích các cơ số $4, 9, 6, 8$ ra thừa số nguyên tố:\\\\
$4^{%s} = (2^2)^{%s} = 2^{%s}$; $\\quad 9^{%s} = (3^2)^{%s} = 3^{%s}$;\\\\
$6^{%s} = (2 \\cdot 3)^{%s} = 2^{%s} \\cdot 3^{%s}$; $\\quad 8^{%s} = (2^3)^{%s} = 2^{%s}$.\\\\
Thay vào biểu thức $C$, ta có:\\\\
$C = \\dfrac{2^{%s} \\cdot 3^{%s}}{2^{%s} \\cdot 3^{%s} \\cdot 2^{%s}} = \\dfrac{2^{%s} \\cdot 3^{%s}}{2^{%s} \\cdot 3^{%s}} = 2^{%s - %s} \\cdot 3^{%s - %s} = 2^{%s} \\cdot 3^{%s} = (2 \\cdot 3)^{%s} = 6^{%s}$.\\\\
Vậy $C = 6^{%s}$.""" % (
            a, a, exp_2_tu, b, b, exp_3_tu,
            c, c, c, c, d, d, 3 * d,
            exp_2_tu, exp_3_tu, c, c, 3 * d,
            exp_2_tu, exp_3_tu, exp_2_mau, c,
            exp_2_tu, exp_2_mau, exp_3_tu, c, k3, k3, k3, k3, k3
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
