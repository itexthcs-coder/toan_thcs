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

def bt_dang20_p2_b1_c3_hh7(self):
    # Dạng 20 (Ứng dụng thực tế): Phản xạ ánh sáng trên gương phẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_mat_guong = random.choice([25, 30, 32, 35, 40, 48, 52])
        goc_toi = 90 - goc_mat_guong
        goc_sir = 2 * goc_toi
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (I) at (0,0);\n"
            "\\coordinate (M1) at (-2.6,0);\n"
            "\\coordinate (M2) at (2.6,0);\n"
            "\\coordinate (N) at (0,2.4);\n"
            "\\coordinate (S) at (-1.9,1.6);\n"
            "\\coordinate (R) at (1.9,1.6);\n"
            "\\draw[line width=1pt] (M1)--(M2);\n"
            "\\draw[line width=1pt, dashed] (I)--(N);\n"
            "\\draw[line width=1pt, ->] (S)--(I);\n"
            "\\draw[line width=1pt, ->] (I)--(R);\n"
            "\\fill (I) circle (1pt) node[below] {$I$};\n"
            "\\node[above] at (N) {$N$};\n"
            "\\node[above left] at (S) {$S$};\n"
            "\\node[above right] at (R) {$R$};\n"
            "\\node[left] at (M1) {$x$};\n"
            "\\node[right] at (M2) {$y$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Trong thí nghiệm vật lý, một tia sáng chiếu tới mặt gương phẳng $xy$ tại điểm $I$ (tia tới $SI$) và hắt ngược lại (tia phản xạ $IR$). Tia pháp tuyến $IN$ vuông góc với mặt gương $xy$ tại $I$ là tia phân giác của góc $\\widehat{SIR}$. Biết tia tới $SI$ tạo với mặt gương một góc $\\widehat{xIS} = %s^\\circ$ (như hình vẽ).%s"
            % (goc_mat_guong, hinh_ve)
        )
        
        da_a_d = "\\True Tia pháp tuyến $IN$ tạo với mặt gương $xy$ hai góc kề bù, mỗi góc bằng $90^\\circ$"
        da_a_s = "Tia pháp tuyến $IN$ tạo với mặt gương $xy$ hai góc đối đỉnh, mỗi góc bằng $90^\\circ$"
        lg_a = (
            "Vì $Ix$ và $Iy$ là hai tia đối nhau và $IN \\perp xy$ nên $\\widehat{xIN}$ và $\\widehat{yIN}$ là hai góc kề bù, mỗi góc có số đo bằng $90^\\circ$."
        )
        
        da_b_d = "\\True Góc tới $\\widehat{SIN}$ có số đo bằng $%s^\\circ$" % goc_toi
        da_b_s = "Góc tới $\\widehat{SIN}$ có số đo bằng $%s^\\circ$" % goc_mat_guong
        lg_b = (
            "Vì tia $IS$ nằm giữa hai tia $Ix$ và $IN$ nên $\\widehat{xIS} + \\widehat{SIN} = \\widehat{xIN} \\Rightarrow \\widehat{SIN} = 90^\\circ - %s^\\circ = %s^\\circ$."
            % (goc_mat_guong, goc_toi)
        )
        
        da_c_d = "\\True Góc tạo bởi tia tới $SI$ và tia phản xạ $IR$ bằng $%s^\\circ$" % goc_sir
        da_c_s = "Góc tạo bởi tia tới $SI$ và tia phản xạ $IR$ bằng $%s^\\circ$" % goc_toi
        lg_c = (
            "Vì $IN$ là tia phân giác của góc $\\widehat{SIR}$ nên $\\widehat{SIR} = 2 \\cdot \\widehat{SIN} = 2 \\cdot %s^\\circ = %s^\\circ$."
            % (goc_toi, goc_sir)
        )
        
        da_d_d = "\\True Góc tạo bởi tia phản xạ $IR$ và mặt gương bằng góc tạo bởi tia tới $SI$ và mặt gương (cùng bằng $%s^\\circ$)" % goc_mat_guong
        da_d_s = "Góc tạo bởi tia phản xạ $IR$ và mặt gương nhỏ hơn góc tạo bởi tia tới $SI$ và mặt gương"
        lg_d = (
            "Ta có $\\widehat{NIR} = \\widehat{SIN} = %s^\\circ$. Vì tia $IR$ nằm giữa hai tia $IN$ và $Iy$ nên $\\widehat{RIy} = \\widehat{NIy} - \\widehat{NIR} = 90^\\circ - %s^\\circ = %s^\\circ = \\widehat{xIS}$."
            % (goc_toi, goc_toi, goc_mat_guong)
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
