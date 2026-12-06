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

def bt_dang18_p4_b1_c3_hh7(self):
    # Dạng 18: Kỹ thuật cơ khí – Cánh tay robot gắp hàng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoa = random.choice([36, 40, 42, 46, 50, 54, 60, 64])
        aoy = 180 - xoa
        aob = aoy // 2

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (-3,0);
\\coordinate (y) at (3,0);
\\coordinate (A) at (-2.1,1.8);
\\coordinate (B) at (1.5,2.2);
\\draw[line width=1pt] (x)--(y) (O)--(A) (O)--(B);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (x) circle (1pt) node[left] {$x$};
\\fill (y) circle (1pt) node[right] {$y$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Một cánh tay robot công nghiệp có khớp xoay đặt tại điểm $O$ trên băng chuyền thẳng $xy$. Ở trạng thái ban đầu, cánh tay robot $OA$ tạo với hướng băng chuyền $Ox$ một góc $\\widehat{xOA} = %s^\\circ$. Để gắp vật liệu ở phía đối diện, cánh tay robot xoay sang vị trí $OB$ sao cho tia $OB$ là tia phân giác của góc $\\widehat{AOy}$. Tính góc xoay $\\widehat{AOB}$ mà cánh tay robot đã thực hiện.\\\\
%s""" % (xoa, hinh_ve))

        loigiai = ("""Vì hai tia $Ox$ và $Oy$ đối nhau nên hai góc $\\widehat{xOA}$ và $\\widehat{AOy}$ là hai góc kề bù.\\\\
Do đó: $\\widehat{xOA} + \\widehat{AOy} = 180^\\circ$\\\\
$\\widehat{AOy} = 180^\\circ - \\widehat{xOA} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì tia $OB$ là tia phân giác của góc $\\widehat{AOy}$ nên:\\\\
$\\widehat{AOB} = \\dfrac{1}{2}\\widehat{AOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vậy góc xoay $\\widehat{AOB}$ mà cánh tay robot đã thực hiện bằng $%s^\\circ$.""" % (
            xoa, aoy, aoy, aob, aob
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
