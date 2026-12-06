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

def bt_dang17_p4_b1_c3_hh7(self):
    # Dạng 17: Thiết kế kiến trúc – Mái nhà chữ A
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bac = random.choice([104, 108, 112, 116, 120, 124, 128])
        bah = bac // 2
        bad = random.choice([18, 20, 22, 24, 25, 28, 30])
        dah = bah - bad

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,2.5);
\\coordinate (B) at (-3,0);
\\coordinate (C) at (3,0);
\\coordinate (H) at (0,0);
\\coordinate (D) at (-1.2,0);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(D);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (H) circle (1pt) node[below] {$H$};
\\fill (D) circle (1pt) node[below] {$D$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Một ngôi nhà có phần mái thiết kế dạng chữ A cân đối với góc đỉnh mái là $\\widehat{BAC} = %s^\\circ$. Để tăng độ vững chắc, kỹ sư lắp đặt một thanh kèo thẳng đứng $AH$ nối từ đỉnh mái $A$ xuống thanh xà ngang $BC$, đồng thời $AH$ là tia phân giác của góc đỉnh mái $\\widehat{BAC}$. Một thanh giằng phụ $AD$ được lắp thêm nằm giữa $AB$ và $AH$ sao cho $\\widehat{BAD} = %s^\\circ$. Tính góc tạo bởi thanh giằng phụ $AD$ và thanh kèo thẳng đứng $AH$.\\\\
%s""" % (bac, bad, hinh_ve))

        loigiai = ("""Vì $AH$ là tia phân giác của góc $\\widehat{BAC}$ nên:\\\\
$\\widehat{BAH} = \\dfrac{1}{2}\\widehat{BAC} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì thanh giằng phụ $AD$ nằm giữa hai cạnh $AB$ và $AH$ nên:\\\\
$\\widehat{BAD} + \\widehat{DAH} = \\widehat{BAH}$\\\\
$\\widehat{DAH} = \\widehat{BAH} - \\widehat{BAD} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy góc tạo bởi thanh giằng phụ $AD$ và thanh kèo thẳng đứng $AH$ bằng $%s^\\circ$.""" % (
            bac, bah, bah, bad, dah, dah
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
