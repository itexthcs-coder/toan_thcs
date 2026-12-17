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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang12_p3_b4_c9_hh7(self):
    while True:
        a = random.randint(3, 8)
        b = random.randint(3, 8)
        c = random.randint(3, 8)
        # BĐT tam giác cho 2a, 2b, 2c (tức a,b,c)
        if a + b > c and a + c > b and b + c > a:
            break
    am = 3 * a
    bn = 3 * b
    cp = 3 * c
    P = 2 * a + 2 * b + 2 * c

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại $G$. Trên tia đối của tia $MA$, lấy điểm $E$ sao cho $ME = MG$. Biết $AM = %s\\text{ cm}$, $BN = %s\\text{ cm}$ và chu vi $\\Delta GEC$ bằng $%s\\text{ cm}$. Độ dài đường trung tuyến $CP$ bằng bao nhiêu cm?'''
        % (str(am), str(bn), str(P))
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(cp)
    loigiai = (
        '''Vì $M$ là trung điểm của $BC$ nên $MB = MC$. Xét $\\Delta GMB$ và $\\Delta EMC$ có:\\\\
$MG = ME$ (giả thiết), $\\widehat{GMB} = \\widehat{EMC}$ (hai góc đối đỉnh), $MB = MC$ (chứng minh trên).\\\\
Suy ra $\\Delta GMB = \\Delta EMC$ (c.g.c), do đó $EC = GB = \\dfrac{2}{3}BN = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Lại có $GE = GM + ME = 2GM = GA = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Chu vi $\\Delta GEC$ là $GE + EC + GC = %s\\text{ cm}$, suy ra $GC = %s - (%s + %s) = %s\\text{ cm}$.\\\\
Vậy độ dài đường trung tuyến $CP = \\dfrac{3}{2}GC = \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$.'''
        % (str(bn), str(2 * b), str(am), str(2 * a), str(P), str(P), str(2 * a), str(2 * b), str(2 * c), str(2 * c), str(cp))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
