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

from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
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
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang20_p4_b1_c3_hh7(self):
    # Dạng 20: Quy hoạch giao thông – Ngã tư đường phố
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        aoc = random.choice([44, 48, 52, 54, 58, 62, 66, 70])
        aod = 180 - aoc
        aoe = aod // 2
        coe = aoc + aoe

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (-3,0);
\\coordinate (B) at (3,0);
\\coordinate (C) at (-1.5,2.2);
\\coordinate (D) at (1.5,-2.2);
\\coordinate (E) at (-0.9,-2.4);
\\draw[line width=1pt] (A)--(B) (C)--(D) (O)--(E);
\\fill (O) circle (1pt) node[above right] {$O$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (C) circle (1pt) node[above left] {$C$};
\\fill (D) circle (1pt) node[below right] {$D$};
\\fill (E) circle (1pt) node[below left] {$E$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Tại một ngã tư, hai tuyến đường thẳng $AB$ và $CD$ giao nhau tại bùng binh trung tâm $O$, tạo thành góc nhọn $\\widehat{AOC} = %s^\\circ$. Thành phố dự định mở thêm một tuyến đường nhánh xuất phát từ bùng binh $O$ theo hướng tia $OE$ là tia phân giác của góc tù $\\widehat{AOD}$ để giảm tải giao thông. Tính góc hợp bởi tuyến đường nhánh $OE$ và tuyến đường $OC$.\\\\
%s""" % (aoc, hinh_ve))

        loigiai = ("""Vì hai tia $OC$ và $OD$ đối nhau nên hai góc $\\widehat{AOC}$ và $\\widehat{AOD}$ là hai góc kề bù.\\\\
Do đó: $\\widehat{AOC} + \\widehat{AOD} = 180^\\circ$\\\\
$\\widehat{AOD} = 180^\\circ - \\widehat{AOC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì tia $OE$ là tia phân giác của góc $\\widehat{AOD}$ nên:\\\\
$\\widehat{AOE} = \\dfrac{1}{2}\\widehat{AOD} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì tia $OA$ nằm giữa hai tia $OC$ và $OE$ nên:\\\\
$\\widehat{COE} = \\widehat{AOC} + \\widehat{AOE} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
Vậy góc hợp bởi tuyến đường nhánh $OE$ và tuyến đường $OC$ bằng $%s^\\circ$.""" % (
            aoc, aod, aod, aoe, aoc, aoe, coe, coe
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
