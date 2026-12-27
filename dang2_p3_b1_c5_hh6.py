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

def bt_dang2_p3_b1_c5_hh6(self):
    # Dạng 2: Tính số đo góc trên hình đối xứng qua trục kết hợp góc bẹt (TikZ)
    k = random.choice([25, 30, 35, 40, 42, 48, 50, 55, 62])
    goc_bac = 180 - 2 * k
    goc_bam = 90 - k
    hoi = random.choice(['bam', 'bac'])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (x) at (-2.8,2.4);\n'
        '\\coordinate (y) at (2.8,2.4);\n'
        '\\coordinate (B) at (-1.5,0);\n'
        '\\coordinate (C) at (1.5,0);\n'
        '\\coordinate (M) at (0,0);\n'
        '\\draw[line width=1pt] (x)--(y);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0,-0.4)--(0,2.9) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below right] {$M$};\n'
        '\\node[above] at (x) {$x$};\n'
        '\\node[above] at (y) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if hoi == 'bam':
        kq_str = str(goc_bam)
        cau_hoi_cuoi = 'Số đo góc $\\widehat{BAM}$ bằng bao nhiêu độ?'
        giai_cuoi = 'Vì $d$ là trục đối xứng nên tia $AM$ chia đôi $\\widehat{BAC}$, suy ra $\\widehat{BAM} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\Vậy đáp án là $%s$.' % (goc_bac, kq_str, kq_str)
    else:
        kq_str = str(goc_bac)
        cau_hoi_cuoi = 'Số đo góc $\\widehat{BAC}$ bằng bao nhiêu độ?'
        giai_cuoi = 'Vậy $\\widehat{BAC} = %s^\\circ$ và đáp án là $%s$.' % (kq_str, kq_str)

    noidungcauhoi = (
        'Cho đường thẳng $xy$ đi qua điểm $A$ và tam giác $ABC$ nằm về một phía của $xy$ nhận đường thẳng $d$ đi qua $A$ và trung điểm $M$ của $BC$ làm trục đối xứng (như hình vẽ). Biết $\\widehat{xAB} = %s^\\circ$ và khi gấp hình theo $d$, tia $Ax$ chồng khít lên tia $Ay$. %s\n%s'
        % (k, cau_hoi_cuoi, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Khi gấp hình theo trục đối xứng $d$, tia $Ax$ chồng khít lên tia $Ay$ và cạnh $AB$ chồng khít lên cạnh $AC$.\\\\'
        'Suy ra $\\widehat{yAC} = \\widehat{xAB} = %s^\\circ$.\\\\'
        'Do $\\widehat{xAy} = 180^\\circ$ (góc bẹt) nên:\\\\'
        '$\\widehat{BAC} = 180^\\circ - (\\widehat{xAB} + \\widehat{yAC}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\'
        '%s'
        % (k, k, k, goc_bac, giai_cuoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
