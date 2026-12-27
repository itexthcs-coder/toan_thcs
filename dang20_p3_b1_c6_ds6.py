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

def bt_dang20_p3_b1_c6_ds6(self):
    # Dạng 20: Bài toán thực tế thống kê sản phẩm đạt chuẩn của hai phân xưởng có tỉ lệ bằng nhau
    p = random.choice([7, 8, 9, 11, 13, 14, 17, 19])
    q = random.choice([10, 12, 15, 20])
    while p >= q or math.gcd(p, q) != 1:
        p = random.choice([7, 9, 11, 13, 17, 19])
        q = 20
    k1 = random.choice([6, 8, 10, 12])
    k2 = random.choice([15, 18, 20, 24, 25])
    while k2 == k1:
        k2 = 25

    ok1, tot1 = p * k1, q * k1
    tot2 = q * k2
    ok2 = p * k2
    fail2 = tot2 - ok2
    ask_fail = random.choice([True, False])

    if ask_fail:
        kq_str = str(fail2)
        noidungcauhoi = ('Phân xưởng $A$ kiểm tra $%s$ sản phẩm thấy có $%s$ sản phẩm đạt chuẩn. Phân xưởng $B$ sản xuất $%s$ sản phẩm với tỉ lệ đạt chuẩn bằng với phân xưởng $A$ (hai phân số $\\dfrac{\\text{sản phẩm đạt chuẩn}}{\\text{tổng sản phẩm}}$ bằng nhau). Hỏi ở phân xưởng $B$ có bao nhiêu sản phẩm \\textbf{không} đạt chuẩn?' % (tot1, ok1, tot2))
        loigiai = ('Tỉ lệ sản phẩm đạt chuẩn của phân xưởng $A$ viết dưới dạng phân số tối giản là:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Gọi số sản phẩm đạt chuẩn của phân xưởng $B$ là $x$, ta có: $\\dfrac{x}{%s} = \\dfrac{%s}{%s} \\Rightarrow x = \\dfrac{%s \\cdot %s}{%s} = %s$ (sản phẩm).\\\\Số sản phẩm không đạt chuẩn của phân xưởng $B$ là: $%s - %s = %s$ (sản phẩm).\\\\Vậy đáp án là $%s$.' % (ok1, tot1, p, q, tot2, p, q, p, tot2, q, ok2, tot2, ok2, kq_str, kq_str))
    else:
        kq_str = str(ok2)
        noidungcauhoi = ('Phân xưởng $A$ kiểm tra $%s$ sản phẩm thấy có $%s$ sản phẩm đạt chuẩn. Phân xưởng $B$ sản xuất $%s$ sản phẩm với tỉ lệ đạt chuẩn bằng với phân xưởng $A$ (hai phân số $\\dfrac{\\text{sản phẩm đạt chuẩn}}{\\text{tổng sản phẩm}}$ bằng nhau). Hỏi phân xưởng $B$ có bao nhiêu sản phẩm đạt chuẩn?' % (tot1, ok1, tot2))
        loigiai = ('Rút gọn tỉ lệ đạt chuẩn của phân xưởng $A$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Gọi số sản phẩm đạt chuẩn của phân xưởng $B$ là $x$, ta có: $\\dfrac{x}{%s} = \\dfrac{%s}{%s} \\Rightarrow x = \\dfrac{%s \\cdot %s}{%s} = %s$ (sản phẩm).\\\\Vậy đáp án là $%s$.' % (ok1, tot1, p, q, tot2, p, q, p, tot2, q, kq_str, kq_str))

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
