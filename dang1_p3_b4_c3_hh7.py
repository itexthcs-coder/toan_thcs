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
### CÔNG CỤ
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p3_b4_c3_hh7(self):
    # Dạng 1: Chứng minh và tính góc tạo bởi hai tia phân giác của cặp góc trong cùng phía
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_tong = 180
        g_aib = 90
        kq_str = str(g_aib)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.5,2.5);\n"
            "\\coordinate (B) at (3.2,0);\n"
            "\\coordinate (A1) at (-0.5,2.5);\n"
            "\\coordinate (A2) at (5.5,2.5);\n"
            "\\coordinate (B1) at (-0.5,0);\n"
            "\\coordinate (B2) at (5.5,0);\n"
            "\\coordinate (C1) at (0.8,3.6);\n"
            "\\coordinate (C2) at (3.9,-1.1);\n"
            "\\coordinate (I) at (3.4,1.35);\n"
            "\\draw[line width=1pt] (A1)--(A2) node[above left] {$a$};\n"
            "\\draw[line width=1pt] (B1)--(B2) node[below left] {$b$};\n"
            "\\draw[line width=1pt] (C1)--(C2) node[right] {$c$};\n"
            "\\draw[line width=1pt] (A)--(I)--(B);\n"
            "\\fill (A) circle (1pt) node[above right] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (I) circle (1pt) node[right] {$I$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho đường thẳng $c$ cắt hai đường thẳng song song $a$ và $b$ lần lượt tại $A$ và $B$. "
            "Hai tia phân giác của một cặp góc trong cùng phía cắt nhau tại $I$ (như hình vẽ). "
            "Số đo góc $\\widehat{AIB}$ bằng bao nhiêu độ?\n%s"
            % (hinh_ve)
        )

        loigiai = (
            "Vì $a // b$ nên hai góc trong cùng phía $\\widehat{IAB}$ và $\\widehat{IBA}$ (trước khi kẻ phân giác là $\\widehat{CAB}$ và $\\widehat{DBA}$) bù nhau, tức là:\\\\*"
            "$\\widehat{CAB} + \\widehat{DBA} = %s^\\circ$.\\\\*"
            "Vì $AI$ là tia phân giác của góc $\\widehat{CAB}$ nên $\\widehat{IAB} = \\dfrac{1}{2}\\widehat{CAB}$.\\\\*"
            "Vì $BI$ là tia phân giác của góc $\\widehat{DBA}$ nên $\\widehat{IBA} = \\dfrac{1}{2}\\widehat{DBA}$.\\\\*"
            "Do đó $\\widehat{IAB} + \\widehat{IBA} = \\dfrac{1}{2}(\\widehat{CAB} + \\widehat{DBA}) = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\*"
            "Xét tam giác $AIB$ có tổng ba góc bằng $180^\\circ$ nên:\\\\*"
            "$\\widehat{AIB} = 180^\\circ - (\\widehat{IAB} + \\widehat{IBA}) = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{AIB}$ bằng $%s^\\circ$."
            % (g_tong, g_tong, g_aib, g_aib, g_aib, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
