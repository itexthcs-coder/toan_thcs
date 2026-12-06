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

def bt_dang1_p3_b1_c4_hh7(self):
    # Dạng 1: Tìm số đo góc lớn nhất của tam giác khi biết tỉ lệ ba góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ti_le = [
            (2, 3, 4), (1, 2, 3), (1, 3, 5), (2, 3, 5),
            (3, 4, 5), (1, 2, 6), (2, 3, 7), (1, 4, 5), (3, 5, 7)
        ]
        a, b, c = random.choice(bo_ti_le)
        tong_ti_le = a + b + c
        k = 180 // tong_ti_le
        goc_a = a * k
        goc_b = b * k
        goc_c = c * k
        kq_str = str(goc_c)

        noidungcauhoi = ('''Cho tam giác $ABC$ có số đo các góc $\\widehat{A}, \\widehat{B}, \\widehat{C}$ lần lượt tỉ lệ với $%s; %s; %s$. Số đo góc lớn nhất của tam giác $ABC$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tabular}{|c|c|c|c|}
        \\hline
        Góc & $\\widehat{A}$ & $\\widehat{B}$ & $\\widehat{C}$ \\\\
        \\hline
        Tỉ lệ & $%s$ & $%s$ & $%s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}''' % (a, b, c, a, b, c))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Xét tam giác $ABC$, theo định lí tổng ba góc trong một tam giác ta có $\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^\\circ$.\\*
        Vì số đo các góc $\\widehat{A}, \\widehat{B}, \\widehat{C}$ lần lượt tỉ lệ với $%s; %s; %s$ nên ta có:
        $$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s}.$$
        Áp dụng tính chất của dãy tỉ số bằng nhau ta được:
        $$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s} = \\dfrac{\\widehat{A} + \\widehat{B} + \\widehat{C}}{%s + %s + %s} = \\dfrac{180^\\circ}{%s} = %s^\\circ.$$
        Suy ra $\\widehat{A} = %s \\cdot %s^\\circ = %s^\\circ$; $\\widehat{B} = %s \\cdot %s^\\circ = %s^\\circ$; $\\widehat{C} = %s \\cdot %s^\\circ = %s^\\circ$.\\*
        Vậy số đo góc lớn nhất của tam giác $ABC$ bằng $%s^\\circ$.'''
        % (a, b, c, a, b, c, a, b, c, a, b, c, tong_ti_le, k,
           a, k, goc_a, b, k, goc_b, c, k, goc_c, goc_c))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
