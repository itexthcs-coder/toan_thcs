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

def bt_dang9_p4_b1_c3_hh7(self):
    # Dạng 9: Chứng minh tia đối của tia phân giác cũng là tia phân giác của góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ten_dinh = random.choice(['O', 'I', 'M'])
        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (-3,0);
\\coordinate (B) at (3,0);
\\coordinate (C) at (-1.4,2.2);
\\coordinate (D) at (1.4,-2.2);
\\coordinate (x) at (-2.5,1.4);
\\coordinate (y) at (2.5,-1.4);
\\draw[line width=1pt] (A)--(B) (C)--(D) (x)--(y);
\\fill (O) circle (1pt) node[above right] {$%s$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (C) circle (1pt) node[above left] {$C$};
\\fill (D) circle (1pt) node[below right] {$D$};
\\fill (x) circle (1pt) node[above left] {$x$};
\\fill (y) circle (1pt) node[below right] {$y$};
\\end{tikzpicture}
\\end{center}""" % ten_dinh

        noidungcauhoi = ("""Cho hai đường thẳng $AB$ và $CD$ cắt nhau tại $%s$. Gọi $%sx$ là tia phân giác của góc $\\widehat{A%sC}$, và $%sy$ là tia đối của tia $%sx$. Chứng minh rằng tia $%sy$ là tia phân giác của góc $\\widehat{B%sD}$.\\\\
%s""" % (ten_dinh, ten_dinh, ten_dinh, ten_dinh, ten_dinh, ten_dinh, ten_dinh, hinh_ve))

        loigiai = ("""Vì hai đường thẳng $AB$ và $CD$ cắt nhau tại $%s$ và $%sy$ là tia đối của tia $%sx$ nên:\\\\
- Hai góc $\\widehat{B%sy}$ và $\\widehat{A%sx}$ là hai góc đối đỉnh, suy ra $\\widehat{B%sy} = \\widehat{A%sx}$. (1)\\\\
- Hai góc $\\widehat{D%sy}$ và $\\widehat{C%sx}$ là hai góc đối đỉnh, suy ra $\\widehat{D%sy} = \\widehat{C%sx}$. (2)\\\\
Mặt khác, vì $%sx$ là tia phân giác của góc $\\widehat{A%sC}$ nên:\\\\
$\\widehat{A%sx} = \\widehat{C%sx}$. (3)\\\\
Từ (1), (2) và (3) suy ra $\\widehat{B%sy} = \\widehat{D%sy}$.\\\\
Hơn nữa, vì $%sx$ nằm giữa hai tia $%sA, %sC$ nên tia đối $%sy$ cũng nằm giữa hai tia đối $%sB$ và $%sD$.\\\\
Vậy tia $%sy$ là tia phân giác của góc $\\widehat{B%sD}$.""" % (
            ten_dinh, ten_dinh, ten_dinh,
            ten_dinh, ten_dinh, ten_dinh, ten_dinh,
            ten_dinh, ten_dinh, ten_dinh, ten_dinh,
            ten_dinh, ten_dinh, ten_dinh, ten_dinh,
            ten_dinh, ten_dinh,
            ten_dinh, ten_dinh, ten_dinh, ten_dinh, ten_dinh, ten_dinh,
            ten_dinh, ten_dinh
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
