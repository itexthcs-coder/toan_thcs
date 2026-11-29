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


def bt_dang9_p3_b5_c9_hh8(self):
    # Dạng 9: Tính tích độ dài hai đoạn thẳng tạo bởi cát tuyến qua đỉnh hình thoi góc 60 độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.randint(4, 15)
        tich = a ** 2
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.4,0);\n'
            '\\coordinate (M) at (4.2,0);\n'
            '\\coordinate (D) at (1.2,2.08);\n'
            '\\coordinate (C) at (3.6,2.08);\n'
            '\\coordinate (N) at (intersection of M--C and A--D);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (B)--(M)--(N)--(D) (B)--(D);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (M) circle (1pt) node[below right] {$M$};\n'
            '\\fill (N) circle (1pt) node[above] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hình thoi $ABCD$ có góc $\\widehat{A} = 60^\\circ$ và cạnh bằng $%s\\text{ cm}$. Một đường thẳng quay quanh đỉnh $C$ cắt tia đối của tia $BA$ tại $M$ và cắt tia đối của tia $DA$ tại $N$. Tính tích độ dài $BM \\cdot DN$ (đơn vị: $\\text{cm}^2$).%s'''
            % (a, hinhve)
        )
        
        loigiai = (
            '''Hình thoi $ABCD$ có $AB = AD = BC = CD = %s\\text{ cm}$ và $\\widehat{A} = 60^\\circ$ nên tam giác $ABD$ là tam giác đều, suy ra $\\widehat{ABD} = \\widehat{ADB} = 60^\\circ$ và $BD = %s\\text{ cm}$.\\
Do đó $\\widehat{MBC} = 180^\\circ - \\widehat{ABC} = 60^\\circ$ và $\\widehat{CDN} = 180^\\circ - \\widehat{ADC} = 60^\\circ$, suy ra $\\widehat{MBC} = \\widehat{CDN} = 60^\\circ$ và $\\widehat{CBD} = \\widehat{CDB} = 60^\\circ$.\\
Xét tam giác $MBC$ và tam giác $CDN$ có:\\
$\\widehat{MBC} = \\widehat{CDN} = 60^\\circ$;\\
$\\widehat{BMC} = \\widehat{DCN}$ (hai góc đồng vị do $BM // CD$).\\
Suy ra $\\triangle MBC \\backsim \\triangle CDN$ (g.g), do đó $\\dfrac{BM}{CD} = \\dfrac{BC}{DN}$.\\
Vậy $BM \\cdot DN = BC \\cdot CD = %s \\cdot %s = %s\\text{ (cm}^2)$.'''
            % (a, a, a, a, tich)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(tich)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
