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

def bt_dang14_p3_b4_c3_hh7(self):
    # Dạng 14: Vận dụng tính chất góc kề bù, góc vuông và tỉ số (làm tròn số thập phân bằng Decimal)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([3, 4, 5, 7, 8, 9, 11])
        # AOB + BOC = 180 và AOB = (1/k)*BOC => BOC = 180*k/(k+1), AOB = 180/(k+1)
        aob = Rational(180, k + 1)
        boc = Rational(180 * k, k + 1)
        aod = aob + 90
        doc = boc - 90
        ty_so = Rational(aod, doc)
        number = Decimal(float(ty_so))
        kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (-3,0);\n"
            "\\coordinate (C) at (3,0);\n"
            "\\coordinate (B) at (-2.2,1.5);\n"
            "\\coordinate (D) at (1.5,2.2);\n"
            "\\draw[line width=1pt] (A)--(C);\n"
            "\\draw[line width=1pt] (O)--(B) node[above left] {$B$};\n"
            "\\draw[line width=1pt] (O)--(D) node[above right] {$D$};\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[left] at (A) {$A$};\n"
            "\\node[right] at (C) {$C$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai góc kề bù $\\widehat{AOB}$ và $\\widehat{BOC}$ biết $\\widehat{AOB} = \\dfrac{1}{%s}\\widehat{BOC}$. "
            "Kẻ tia $OD \\perp OB$ sao cho tia $OD$ nằm trong góc $\\widehat{BOC}$. "
            "Tính tỉ số $\\dfrac{\\widehat{AOD}}{\\widehat{DOC}}$ (làm tròn kết quả đến hàng phần trăm).\n%s"
            % (k, hinh_ve)
        )

        loigiai = (
            "Vì $\\widehat{AOB}$ và $\\widehat{BOC}$ là hai góc kề bù nên $\\widehat{AOB} + \\widehat{BOC} = 180^\\circ$.\\\\*"
            "Thay $\\widehat{AOB} = \\dfrac{1}{%s}\\widehat{BOC}$, ta được $\\left(\\dfrac{1}{%s} + 1\\right)\\widehat{BOC} = 180^\\circ \\Rightarrow \\widehat{BOC} = %s^\\circ$ và $\\widehat{AOB} = %s^\\circ$.\\\\*"
            "Vì $OD \\perp OB$ và tia $OD$ nằm trong góc $\\widehat{BOC}$ nên $\\widehat{BOD} = 90^\\circ$.\\\\*"
            "Do đó $\\widehat{DOC} = \\widehat{BOC} - \\widehat{BOD} = %s^\\circ - 90^\\circ = %s^\\circ$.\\\\*"
            "Vì tia $OB$ nằm giữa hai tia $OA$ và $OD$ nên $\\widehat{AOD} = \\widehat{AOB} + \\widehat{BOD} = %s^\\circ + 90^\\circ = %s^\\circ$.\\\\*"
            "Vậy tỉ số $\\dfrac{\\widehat{AOD}}{\\widehat{DOC}} = \\dfrac{%s}{%s} = %s \\approx %s$."
            % (k, k, latex(boc), latex(aob), latex(boc), latex(doc), latex(aob), latex(aod), latex(aod), latex(doc), latex(ty_so), str(kq_str))
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
