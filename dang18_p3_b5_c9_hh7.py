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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang18_p3_b5_c9_hh7(self):
    while True:
        alpha = random.randint(50, 78)
        gB = random.randint(46, 78)
        gC = 180 - alpha - gB
        if 34 <= gC <= 82:
            break
    bhc = 180 - alpha
    hac = 90 - gC

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,1.6);\n'
        '\\coordinate (B) at (4.4,3.2);\n'
        '\\coordinate (C) at (4.8,0.0);\n'
        '\\coordinate (H) at (3.2,1.6);\n'
        '\\coordinate (I) at (4.61,1.52);\n'
        '\\draw[line width=1pt] (A)--(5.5,3.6) node[above] {$b$};\n'
        '\\draw[line width=1pt] (A)--(5.8,-0.33) node[below] {$c$};\n'
        '\\draw[line width=1pt] (B)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(I) (B)--(H) (C)--(H);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\fill (I) circle (1pt) node[right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Hai tuyến đường thẳng $b, c$ cắt nhau tại ngã ba $A$. Kỹ sư đặt hai trạm $B \\in b$ và $C \\in c$ sao cho cột mốc $H$ bên trong góc $\\widehat{bAc}$ là trực tâm của $\\Delta ABC$, tia $AH$ cắt đoạn $BC$ tại $I$ (như hình vẽ).
%s
Biết $\\widehat{BHC} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$. Số đo góc $\\widehat{HAC}$ bằng bao nhiêu độ?'''
        % (tikz_code, str(bhc), str(gB))
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(hac)
    loigiai = (
        '''Vì $H$ là trực tâm của $\\Delta ABC$ nên $\\widehat{BAC} = 180^\\circ - \\widehat{BHC} = 180^\\circ - %s^\\circ = %s^\\circ$ (chứng minh qua hai tam giác vuông tại chân đường cao kẻ từ $B, C$).\\\\
Trong $\\Delta ABC$, ta có $\\widehat{ACB} = 180^\\circ - (\\widehat{BAC} + \\widehat{ABC}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\
Vì $H$ là trực tâm nên đường thẳng $AI$ là đường cao, suy ra $AI \\perp BC$ tại $I$.\\\\
Xét $\\Delta AIC$ vuông tại $I$, ta có $\\widehat{HAC} = \\widehat{IAC} = 90^\\circ - \\widehat{ACB} = 90^\\circ - %s^\\circ = %s^\\circ$.'''
        % (str(bhc), str(alpha), str(alpha), str(gB), str(gC), str(gC), str(hac))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
