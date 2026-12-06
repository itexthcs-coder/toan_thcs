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

def bt_dang1_p2_b1_c3_hh7(self):
    # Dạng 1: Hai góc kề bù có tỉ số số đo cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k = random.choice([2, 3, 4, 5, 8])
        y_deg = 180 // (k + 1)
        x_deg = k * y_deg
        hieu_deg = abs(x_deg - y_deg)
        hieu_sai = hieu_deg + 10
        y_sai = y_deg + 15
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (-2.5,0);\n"
            "\\coordinate (Y) at (2.5,0);\n"
            "\\coordinate (Z) at (1.1,2.0);\n"
            "\\draw[line width=1pt] (X)--(Y) (O)--(Z);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[left] at (X) {$x$};\n"
            "\\node[right] at (Y) {$y$};\n"
            "\\node[above right] at (Z) {$z$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho hai góc $\\widehat{xOz}$ và $\\widehat{zOy}$ kề bù (như hình vẽ). Biết rằng số đo góc $\\widehat{xOz}$ gấp $%s$ lần số đo góc $\\widehat{zOy}$.%s"
            % (k, hinh_ve)
        )
        
        da_a_d = "\\True Hai tia $Ox$ và $Oy$ là hai tia đối nhau"
        da_a_s = "Hai tia $Ox$ và $Oy$ là hai tia trùng nhau"
        lg_a = (
            "Vì $\\widehat{xOz}$ và $\\widehat{zOy}$ là hai góc kề bù nên chúng có một cạnh chung là tia $Oz$ và hai cạnh còn lại $Ox$, $Oy$ là hai tia đối nhau."
        )
        
        da_b_d = "\\True Tổng số đo của hai góc $\\widehat{xOz}$ và $\\widehat{zOy}$ bằng $180^\\circ$"
        da_b_s = "Tổng số đo của hai góc $\\widehat{xOz}$ và $\\widehat{zOy}$ bằng $90^\\circ$"
        lg_b = (
            "Theo tính chất của hai góc kề bù, tổng số đo hai góc kề bù luôn bằng $180^\\circ$, tức là $\\widehat{xOz} + \\widehat{zOy} = 180^\\circ$."
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{zOy}$ bằng $%s^\\circ$" % y_deg
        da_c_s = "Số đo góc $\\widehat{zOy}$ bằng $%s^\\circ$" % y_sai
        lg_c = (
            "Vì $\\widehat{xOz} = %s \\cdot \\widehat{zOy}$ và $\\widehat{xOz} + \\widehat{zOy} = 180^\\circ$ nên ta có:\\\\"
            "$%s \\cdot \\widehat{zOy} + \\widehat{zOy} = 180^\\circ \\Rightarrow %s \\cdot \\widehat{zOy} = 180^\\circ \\Rightarrow \\widehat{zOy} = \\dfrac{180^\\circ}{%s} = %s^\\circ$."
            % (k, k, k + 1, k + 1, y_deg)
        )
        
        da_d_d = "\\True Hiệu số đo giữa góc $\\widehat{xOz}$ và góc $\\widehat{zOy}$ là $%s^\\circ$" % hieu_deg
        da_d_s = "Hiệu số đo giữa góc $\\widehat{xOz}$ và góc $\\widehat{zOy}$ là $%s^\\circ$" % hieu_sai
        lg_d = (
            "Số đo góc $\\widehat{xOz}$ là: $\\widehat{xOz} = %s \\cdot %s^\\circ = %s^\\circ$.\\\\"
            "Hiệu số đo giữa hai góc là: $\\widehat{xOz} - \\widehat{zOy} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (k, y_deg, x_deg, x_deg, y_deg, hieu_deg)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
