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

def bt_dang19_p2_b1_c3_hh7(self):
    # Dạng 19 (Ứng dụng thực tế): Khung cánh diều sáo
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bad = random.choice([68, 72, 76, 80, 84, 88])
        bac = bad // 2
        abd = 90 - bac
        ke_bu_abd = 180 - abd
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.2);\n"
            "\\coordinate (C) at (0,-2.6);\n"
            "\\coordinate (O) at (0,0.6);\n"
            "\\coordinate (B) at (-1.8,0.6);\n"
            "\\coordinate (D) at (1.8,0.6);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n"
            "\\draw[line width=1pt] (0,0.85)--(0.25,0.85)--(0.25,0.6);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Một bạn học sinh làm khung một chiếc diều hình tứ giác $ABCD$ có hai thanh tre $AC$ (trục dọc) và $BD$ (trục ngang) buộc vuông góc với nhau tại $O$. Thanh tre $AC$ đồng thời chia đôi góc đỉnh $A$ với $\\widehat{BAD} = %s^\\circ$ (như hình vẽ).%s"
            % (bad, hinh_ve)
        )
        
        da_a_d = "\\True Hai thanh tre $AC$ và $BD$ tạo thành bốn góc vuông tại điểm buộc $O$"
        da_a_s = "Hai thanh tre $AC$ và $BD$ chỉ tạo thành hai góc vuông tại điểm buộc $O$"
        lg_a = (
            "Vì hai đường thẳng $AC$ và $BD$ cắt nhau và vuông góc tại $O$ nên cả bốn góc $\\widehat{AOB}, \\widehat{BOC}, \\widehat{COD}, \\widehat{DOA}$ đều bằng $90^\\circ$."
        )
        
        da_b_d = "\\True Tia $AC$ là tia phân giác của góc $\\widehat{BAD}$"
        da_b_s = "Tia $BD$ là tia phân giác của góc $\\widehat{BAD}$"
        lg_b = (
            "Tia $AC$ nằm giữa hai cạnh $AB, AD$ và chia đôi góc $\\widehat{BAD}$ thành hai góc bằng nhau nên $AC$ là tia phân giác của góc $\\widehat{BAD}$."
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{BAC}$ bằng $%s^\\circ$" % bac
        da_c_s = "Số đo góc $\\widehat{BAC}$ bằng $%s^\\circ$" % bad
        lg_c = (
            "Vì tia $AC$ là tia phân giác của góc $\\widehat{BAD}$ nên $\\widehat{BAC} = \\dfrac{1}{2}\\widehat{BAD} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$."
            % (bad, bac)
        )
        
        da_d_d = "\\True Nếu thanh tre $BD$ tạo với cạnh $AB$ một góc $\\widehat{ABD} = %s^\\circ$ thì góc kề bù với $\\widehat{ABD}$ tại đỉnh $B$ có số đo là $%s^\\circ$" % (abd, ke_bu_abd)
        da_d_s = "Nếu thanh tre $BD$ tạo với cạnh $AB$ một góc $\\widehat{ABD} = %s^\\circ$ thì góc kề bù với $\\widehat{ABD}$ tại đỉnh $B$ có số đo là $%s^\\circ$" % (abd, ke_bu_abd + 10)
        lg_d = (
            "Góc kề bù với $\\widehat{ABD}$ tại đỉnh $B$ có số đo bằng $180^\\circ - \\widehat{ABD} = 180^\\circ - %s^\\circ = %s^\\circ$."
            % (abd, ke_bu_abd)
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
