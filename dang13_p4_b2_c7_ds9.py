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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang13_p4_b2_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            n_hs = random.choice([32, 36, 40, 44, 48])
            pT, pK, pD = random.choice([(25, 50, 25), (25, 45, 30), (20, 50, 30), (30, 50, 20), (25, 55, 20)])
            if (n_hs * pT) % 100 == 0 and (n_hs * pK) % 100 == 0 and (n_hs * pD) % 100 == 0:
                break

        nT = (n_hs * pT) // 100
        nK = (n_hs * pK) // 100
        nD = (n_hs * pD) // 100

        upT = random.randint(2, min(5, nK - 2))
        upK = random.randint(1, min(4, nD - 2))

        mT = nT + upT
        mK = nK - upT + upK
        mD = nD - upK

        def fmt_pct(m, n):
            exact = Decimal(m * 100) / Decimal(n)
            rounded = exact.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            op = '=' if exact == rounded else '\\approx'
            return op, str(rounded).replace('.', ',')

        opT, sT = fmt_pct(mT, n_hs)
        opK, sK = fmt_pct(mK, n_hs)
        opD, sD = fmt_pct(mD, n_hs)

        noidungcauhoi = (
            'Thống kê xếp loại thi đua cuối tháng $10$ của $%s$ học sinh lớp $9\\text{B}$ cho thấy: loại Tốt chiếm $%s\\%%$, loại Khá chiếm $%s\\%%$, loại Đạt chiếm $%s\\%%$. Sang tháng $11$, có $%s$ học sinh từ loại Khá vươn lên đạt loại Tốt và $%s$ học sinh từ loại Đạt vươn lên đạt loại Khá (sĩ số lớp không đổi).\\\\ '
            'a) Tính số học sinh mỗi loại của lớp $9\\text{B}$ trong tháng $10$ và tháng $11$.\\\\ '
            'b) Lập bảng tần số tương đối xếp loại thi đua của lớp $9\\text{B}$ trong tháng $11$ (làm tròn đến hàng phần mười).'
        ) % (n_hs, pT, pK, pD, upT, upK)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong tháng $10$, số học sinh mỗi loại là: Tốt có $%s \\cdot %s\\%% = %s$ (em); Khá có $%s \\cdot %s\\%% = %s$ (em); Đạt có $%s \\cdot %s\\%% = %s$ (em).\\\\ '
            'Sang tháng $11$, số học sinh mỗi loại là: Tốt có $%s + %s = %s$ (em); Khá có $%s - %s + %s = %s$ (em); Đạt có $%s - %s = %s$ (em).\n'
            '\\item Tần số tương đối của từng loại trong tháng $11$ là: Tốt chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; Khá chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; Đạt chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\ '
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|c|c|}\n'
            '\\hline\n'
            'Xếp loại & Tốt & Khá & Đạt \\\\ \n'
            '\\hline\n'
            'Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
            '\\end{enumEX}'
        ) % (n_hs, pT, nT, n_hs, pK, nK, n_hs, pD, nD, nT, upT, mT, nK, upT, upK, mK, nD, upK, mD, mT, n_hs, opT, sT, mK, n_hs, opK, sK, mD, n_hs, opD, sD, sT, sK, sD)
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
