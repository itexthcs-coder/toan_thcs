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

def bt_dang12_p3_b1_c4_hh7(self):
    # Dạng 12: Tìm tham số x khi ba góc của tam giác cho dưới dạng biểu thức đại số
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a1 = randint(1, 3)
            a2 = randint(2, 4)
            a3 = randint(2, 5)
            tong_he_so = a1 + a2 + a3
            x_val = randint(12, 25)
            b1 = randint(-15, 20)
            b2 = randint(-15, 20)
            b3 = 180 - tong_he_so * x_val - b1 - b2
            g1 = a1 * x_val + b1
            g2 = a2 * x_val + b2
            g3 = a3 * x_val + b3
            if abs(b3) <= 25 and b1 != 0 and b2 != 0 and b3 != 0 and g1 > 20 and g2 > 20 and g3 > 20:
                break

        def fmt_expr(a, b):
            sa = 'x' if a == 1 else '%sx' % a
            sb = '+ %s' % b if b > 0 else '- %s' % abs(b)
            return '%s %s' % (sa, sb)

        e1 = fmt_expr(a1, b1)
        e2 = fmt_expr(a2, b2)
        e3 = fmt_expr(a3, b3)
        tong_hang_tu_do = b1 + b2 + b3
        dau_td = '+' if tong_hang_tu_do >= 0 else '-'
        abs_td = abs(tong_hang_tu_do)
        ve_phai = 180 - tong_hang_tu_do
        kq_str = str(x_val)

        noidungcauhoi = ('''Cho tam giác $ABC$ có số đo ba góc lần lượt là $\\widehat{A} = (%s)^\\circ$, $\\widehat{B} = (%s)^\\circ$ và $\\widehat{C} = (%s)^\\circ$. Giá trị của $x$ bằng bao nhiêu?
        \\begin{center}
        \\begin{tabular}{|c|c|c|c|}
        \\hline
        Góc & $\\widehat{A}$ & $\\widehat{B}$ & $\\widehat{C}$ \\\\
        \\hline
        Số đo & $(%s)^\\circ$ & $(%s)^\\circ$ & $(%s)^\\circ$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}''' % (e1, e2, e3, e1, e2, e3))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Xét tam giác $ABC$, theo định lí tổng ba góc trong một tam giác ta có:
        $$\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^\\circ$$
        $$(%s) + (%s) + (%s) = 180$$
        $$%sx %s %s = 180$$
        $$%sx = %s$$
        $$x = %s : %s = %s.$$
        Vậy giá trị của $x$ bằng $%s$.'''
        % (e1, e2, e3, tong_he_so, dau_td, abs_td, tong_he_so, ve_phai, ve_phai, tong_he_so, x_val, x_val))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
