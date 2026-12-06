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

def bt_dang16_p4_b1_c3_hh7(self):
    # Dạng 16: Ứng dụng định luật phản xạ ánh sáng (Gương phẳng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_guong = random.choice([25, 30, 32, 35, 40, 42, 48, 55])
        sin_ang = 90 - g_guong
        sir_ang = 2 * sin_ang

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (I) at (0,0);
\\coordinate (A) at (-3,0);
\\coordinate (B) at (3,0);
\\coordinate (N) at (0,2.6);
\\coordinate (S) at (-2.2,1.8);
\\coordinate (R) at (2.2,1.8);
\\draw[line width=1pt] (A)--(B) (I)--(S) (I)--(R);
\\draw[line width=1pt, dashed] (I)--(N);
\\fill (I) circle (1pt) node[below] {$I$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (N) circle (1pt) node[above] {$N$};
\\fill (S) circle (1pt) node[above left] {$S$};
\\fill (R) circle (1pt) node[above right] {$R$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Trong vật lý, khi một tia sáng $SI$ chiếu tới gương phẳng $AB$ đặt nằm ngang tại điểm $I$ và phản xạ theo tia $IR$, pháp tuyến $IN$ vuông góc với mặt gương đóng vai trò là tia phân giác của góc $\\widehat{SIR}$. Biết tia sáng tới $SI$ hợp với mặt phẳng gương một góc $\\widehat{AIS} = %s^\\circ$. Hãy tính góc tạo bởi tia tới $SI$ và tia phản xạ $IR$.\\\\
%s""" % (g_guong, hinh_ve))

        loigiai = ("""Vì pháp tuyến $IN$ vuông góc với mặt gương $AB$ tại $I$ nên $\\widehat{AIN} = 90^\\circ$.\\\\
Vì tia $IS$ nằm trong góc $\\widehat{AIN}$ nên:\\\\
$\\widehat{AIS} + \\widehat{SIN} = \\widehat{AIN}$\\\\
$\\widehat{SIN} = 90^\\circ - \\widehat{AIS} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì pháp tuyến $IN$ là tia phân giác của góc $\\widehat{SIR}$ nên:\\\\
$\\widehat{SIR} = 2\\widehat{SIN} = 2 \\cdot %s^\\circ = %s^\\circ$.\\\\
Vậy góc tạo bởi tia tới $SI$ và tia phản xạ $IR$ bằng $%s^\\circ$.""" % (
            g_guong, sin_ang, sin_ang, sir_ang, sir_ang
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
