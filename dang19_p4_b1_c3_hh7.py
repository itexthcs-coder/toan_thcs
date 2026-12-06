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

def bt_dang19_p4_b1_c3_hh7(self):
    # Dạng 19: Thể thao – Góc sút bóng vào khung thành
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        apb = random.choice([24, 26, 28, 30, 32, 34, 36])
        apm = apb // 2
        mpc = random.choice([6, 7, 8, 9, 10])
        apc = apm - mpc

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (P) at (0,0);
\\coordinate (A) at (-1.8,2.8);
\\coordinate (B) at (1.8,2.8);
\\coordinate (M) at (0,2.8);
\\coordinate (C) at (-1.1,2.8);
\\draw[line width=1pt] (A)--(B) (P)--(A) (P)--(B) (P)--(M) (P)--(C);
\\fill (P) circle (1pt) node[below] {$P$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (M) circle (1pt) node[above] {$M$};
\\fill (C) circle (1pt) node[above] {$C$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Trên sân bóng đá, một cầu thủ đứng tại điểm $P$ thực hiện cú sút phạt trực tiếp hướng về khung thành có hai cột dọc tại $A$ và $B$. Biết góc sút $\\widehat{APB} = %s^\\circ$. Thủ môn đứng ở vị trí $M$ trên vạch vôi sao cho tia $PM$ là tia phân giác của góc $\\widehat{APB}$. Nếu cầu thủ sút bóng đi theo hướng tia $PC$ nằm trong góc $\\widehat{APM}$ và lệch khỏi hướng thủ môn đứng một góc $\\widehat{MPC} = %s^\\circ$, hãy tính góc lệch $\\widehat{APC}$ của đường bóng so với cột dọc gần nhất $PA$.\\\\
%s""" % (apb, mpc, hinh_ve))

        loigiai = ("""Vì tia $PM$ là tia phân giác của góc $\\widehat{APB}$ nên:\\\\
$\\widehat{APM} = \\dfrac{1}{2}\\widehat{APB} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì tia $PC$ nằm trong góc $\\widehat{APM}$ nên:\\\\
$\\widehat{APC} + \\widehat{MPC} = \\widehat{APM}$\\\\
$\\widehat{APC} = \\widehat{APM} - \\widehat{MPC} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy góc lệch của đường bóng so với cột dọc gần nhất $PA$ bằng $%s^\\circ$.""" % (
            apb, apm, apm, mpc, apc, apc
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
