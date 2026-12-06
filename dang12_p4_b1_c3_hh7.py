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

def bt_dang12_p4_b1_c3_hh7(self):
    # Dạng 12: Hai tia phân giác của hai góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mkn = random.choice([52, 56, 60, 64, 68, 72, 76, 80])
        pkn = mkn // 2
        mpkn = 180 - mkn
        qkp = mkn // 2
        pkq = pkn + mpkn + qkp

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (K) at (0,0);
\\coordinate (m) at (-3,0);
\\coordinate (mp) at (3,0);
\\coordinate (n) at (-1.5,2.2);
\\coordinate (np) at (1.5,-2.2);
\\coordinate (p) at (-2.4,1.3);
\\coordinate (q) at (2.4,-1.3);
\\draw[line width=1pt] (m)--(mp) (n)--(np) (K)--(p) (K)--(q);
\\fill (K) circle (1pt) node[above right] {$K$};
\\fill (m) circle (1pt) node[left] {$m$};
\\fill (mp) circle (1pt) node[right] {$m'$};
\\fill (n) circle (1pt) node[above left] {$n$};
\\fill (np) circle (1pt) node[below right] {$n'$};
\\fill (p) circle (1pt) node[above left] {$p$};
\\fill (q) circle (1pt) node[below right] {$q$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hai đường thẳng $mm'$ và $nn'$ cắt nhau tại điểm $K$ với $\\widehat{mKn} = %s^\\circ$. Gọi $Kp$ là tia phân giác của góc $\\widehat{mKn}$ và $Kq$ là tia phân giác của góc $\\widehat{m'Kn'}$. Tính số đo góc $\\widehat{pKq}$, từ đó suy ra quan hệ vị trí của hai tia $Kp$ và $Kq$.\\\\
%s""" % (mkn, hinh_ve))

        loigiai = ("""Vì hai đường thẳng $mm'$ và $nn'$ cắt nhau tại $K$ nên $\\widehat{mKn}$ và $\\widehat{m'Kn'}$ là hai góc đối đỉnh, suy ra $\\widehat{m'Kn'} = \\widehat{mKn} = %s^\\circ$.\\\\
Vì $Kp$ là tia phân giác của góc $\\widehat{mKn}$ nên:\\\\
$\\widehat{pKn} = \\dfrac{1}{2}\\widehat{mKn} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì $Kq$ là tia phân giác của góc $\\widehat{m'Kn'}$ nên:\\\\
$\\widehat{m'Kq} = \\dfrac{1}{2}\\widehat{m'Kn'} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Mặt khác, hai góc $\\widehat{mKn}$ và $\\widehat{m'Kn}$ kề bù nên:\\\\
$\\widehat{m'Kn} = 180^\\circ - \\widehat{mKn} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Từ hình vẽ ta có tia $Kn$ và tia $Km'$ nằm giữa hai tia $Kp$ và $Kq$, do đó:\\\\
$\\widehat{pKq} = \\widehat{pKn} + \\widehat{m'Kn} + \\widehat{m'Kq} = %s^\\circ + %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
Vì $\\widehat{pKq} = 180^\\circ$ nên hai tia $Kp$ và $Kq$ là hai tia đối nhau.""" % (
            mkn, mkn, pkn, mkn, qkp, mkn, mpkn, pkn, mpkn, qkp, pkq
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
